from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.exceptions import PermissionDenied

from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from django.utils import timezone

from .models import (
    Zone, ZoneCategory, Tree, Branch, ChildBranch, Fruit,
    UserProfile, TreeCategory, Organ
)

from .serializers import (
    ZoneSerializer,
    ZoneCategorySerializer,
    TreeSerializer,
    BranchSerializer,
    ChildBranchSerializer,
    FruitSerializer,
    TreeCategorySerializer,
    OrganSerializer
)


# ==================================
# HELPER
# ==================================
def get_user_profile(user):
    try:
        return UserProfile.objects.get(user=user)
    except UserProfile.DoesNotExist:
        return None


# ==================================
# AUTH
# ==================================
@api_view(['POST'])
def register(request):
    try:
        username = request.data.get("username")
        email = request.data.get("email")
        password = request.data.get("password")
        zone_id = request.data.get("zone")
        plantation_id = request.data.get("plantation")
        organ_id = request.data.get("organ")
        role = request.data.get("role", "worker")

        if not username or not password:
            return Response({"error": "Username and password required"}, status=400)

        if User.objects.filter(username=username).exists():
            return Response({"error": "Username already exists"}, status=400)

        zone = Zone.objects.filter(id=zone_id).first()
        plantation = TreeCategory.objects.filter(id=plantation_id).first()
        organ = Organ.objects.filter(id=organ_id).first()

        user = User.objects.create_user(username=username, email=email, password=password)

        user.is_staff = True
        user.is_superuser = (role == "admin")
        user.save()

        profile, _ = UserProfile.objects.get_or_create(user=user)
        profile.zone = zone
        # Keep plantation aligned with assigned zone whenever zone exists.
        profile.plantation = zone.plantation if zone else plantation
        profile.organ = organ
        profile.role = role
        profile.save()

        refresh = RefreshToken.for_user(user)

        return Response({
            "message": "User registered successfully",
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "role": role,
            "zone": zone.id if zone else None
        })

    except Exception as e:
        return Response({"error": str(e)}, status=500)
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken


@api_view(['POST'])
def login(request):
    username = request.data.get("username")
    password = request.data.get("password")

    # 🔒 Validate input
    if not username or not password:
        return Response({"error": "Username and password are required"}, status=400)

    user = authenticate(username=username, password=password)

    # ❌ Invalid login
    if not user:
        return Response({"error": "Invalid credentials"}, status=401)

    # 🔍 Get profile safely
    profile = get_user_profile(user)

    # ❌ No profile (edge case)
    if not profile:
        return Response({"error": "User profile not found"}, status=400)

    # ❌ No zone assigned (THIS FIXES YOUR ERROR)
    if not profile.zone:
        return Response({
            "error": "No zone assigned to this user. Please contact admin."
        }, status=403)

    # 🔐 Generate token
    refresh = RefreshToken.for_user(user)

    effective_plantation = profile.zone.plantation if profile.zone else profile.plantation

    # ✅ Success response
    return Response({
        "message": "Login successful",
        "access": str(refresh.access_token),
        "refresh": str(refresh),

        "username": user.username,
        "role": profile.role,

        "zone": profile.zone.id,
        "zone_name": profile.zone.name,

        "plantation": effective_plantation.name if effective_plantation else None,
        "plantation_id": effective_plantation.id if effective_plantation else None,

        "organ": profile.organ.name if profile.organ else None,
        "organ_id": profile.organ.id if profile.organ else None,

        "is_admin": user.is_superuser
    })
@api_view(['GET'])
def my_profile(request):
    profile = get_user_profile(request.user)
    effective_plantation = None
    if profile:
        effective_plantation = profile.zone.plantation if profile.zone else profile.plantation

    return Response({
        "username": request.user.username,
        "role": profile.role if profile else "worker",
        "zone": profile.zone.name if profile and profile.zone else None,
        "plantation": effective_plantation.name if effective_plantation else None,
        "organ": profile.organ.name if profile and profile.organ else None,
    })


# ==================================
# TREE CATEGORY
# ==================================
class TreeCategoryViewSet(viewsets.ModelViewSet):
    queryset = TreeCategory.objects.all().order_by("name")
    serializer_class = TreeCategorySerializer
    permission_classes = [AllowAny]


# ==================================
# ZONE CATEGORY ✅ (FIXED)
# ==================================
class ZoneCategoryViewSet(viewsets.ModelViewSet):
    queryset = ZoneCategory.objects.all().order_by("name")
    serializer_class = ZoneCategorySerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        plantation_id = self.request.query_params.get("plantation")

        if plantation_id:
            queryset = queryset.filter(plantation_id=plantation_id)

        return queryset


# ==================================
# ZONE
# ==================================
class ZoneViewSet(viewsets.ModelViewSet):
    serializer_class = ZoneSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = Zone.objects.select_related("plantation", "category").all()

        plantation_id = self.request.query_params.get("plantation")
        category_id = self.request.query_params.get("category")

        if plantation_id:
            queryset = queryset.filter(plantation_id=plantation_id)

        if category_id:
            queryset = queryset.filter(category_id=category_id)

        user = self.request.user

        if not user.is_authenticated or user.is_superuser:
            return queryset

        profile = get_user_profile(user)
        return queryset.filter(id=profile.zone.id) if profile and profile.zone else Zone.objects.none()


# ==================================
# TREE
# ==================================
class TreeViewSet(viewsets.ModelViewSet):
    serializer_class = TreeSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = Tree.objects.select_related("zone", "category")

        if self.request.user.is_superuser:
            return queryset

        profile = get_user_profile(self.request.user)
        if not profile or not profile.zone:
            return Tree.objects.none()

        # Staff can only see trees from their own zone and that zone's plantation category.
        return queryset.filter(
            zone=profile.zone,
            category=profile.zone.plantation
        )

    def perform_create(self, serializer):
        profile = get_user_profile(self.request.user)
        if not profile or not profile.zone:
            raise PermissionDenied("No zone assigned to this user.")

        # Always enforce category from the user's zone plantation.
        serializer.save(
            zone=profile.zone,
            category=profile.zone.plantation
        )

    def perform_update(self, serializer):
        if self.request.user.is_superuser:
            serializer.save()
            return

        profile = get_user_profile(self.request.user)
        if not profile or not profile.zone:
            raise PermissionDenied("No zone assigned to this user.")

        # Prevent staff from changing zone/category outside their assignment.
        serializer.save(
            zone=profile.zone,
            category=profile.zone.plantation
        )


# ==================================
# BRANCH
# ==================================
class BranchViewSet(viewsets.ModelViewSet):
    serializer_class = BranchSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Branch.objects.select_related("tree")

        if self.request.user.is_superuser:
            return queryset

        profile = get_user_profile(self.request.user)
        return queryset.filter(tree__zone=profile.zone) if profile else Branch.objects.none()


# ==================================
# CHILD BRANCH
# ==================================
class ChildBranchViewSet(viewsets.ModelViewSet):
    serializer_class = ChildBranchSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = ChildBranch.objects.select_related("branch__tree")

        if self.request.user.is_superuser:
            return queryset

        profile = get_user_profile(self.request.user)
        return queryset.filter(branch__tree__zone=profile.zone) if profile else ChildBranch.objects.none()


# ==================================
# FRUIT
# ==================================
class FruitViewSet(viewsets.ModelViewSet):
    serializer_class = FruitSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Fruit.objects.select_related("child_branch__branch__tree__zone")

        if self.request.user.is_superuser:
            return queryset

        profile = get_user_profile(self.request.user)
        return queryset.filter(
            child_branch__branch__tree__zone=profile.zone
        ) if profile else Fruit.objects.none()

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        today = timezone.now().date()

        for fruit in queryset:
            if fruit.ripening_date and today >= fruit.ripening_date:
                if fruit.harvest_status not in ["harvested", "ready"]:
                    fruit.harvest_status = "ready"
                    fruit.save(update_fields=["harvest_status"])

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


# ==================================
# HARVEST ALERT
# ==================================
@api_view(['GET'])
def harvest_alert(request):
    today = timezone.now().date()

    fruits = Fruit.objects.filter(
        ripening_date__lte=today
    ).exclude(harvest_status="harvested")

    if not request.user.is_superuser:
        profile = get_user_profile(request.user)
        if profile:
            fruits = fruits.filter(
                child_branch__branch__tree__zone=profile.zone
            )

    return Response({
        "today": today,
        "count": fruits.count(),
        "fruits_ready": FruitSerializer(fruits, many=True).data
    })


# ==================================
# USERS
# ==================================
@api_view(['GET'])
def get_users(request, user_id=None):
    users = User.objects.all()
    data = []

    for user in users:
        profile = getattr(user, 'userprofile', None)
        effective_plantation = None
        if profile:
            effective_plantation = profile.zone.plantation if profile.zone else profile.plantation

        data.append({
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role": profile.role if profile else "worker",
            "zone": profile.zone.name if profile and profile.zone else None,
            "zone_id": profile.zone.id if profile and profile.zone else None,
            "organ": profile.organ.name if profile and profile.organ else None,
            "organ_id": profile.organ.id if profile and profile.organ else None,
            "plantation": effective_plantation.name if effective_plantation else None,
            "plantation_id": effective_plantation.id if effective_plantation else None,
        })

    return Response(data)


@api_view(['PUT'])
def update_user(request, user_id):
    user = User.objects.get(id=user_id)

    if user.is_superuser:
        return Response({"error": "Cannot modify Super Admin"}, status=403)

    user.username = request.data.get("username")
    user.email = request.data.get("email")

    if request.data.get("password"):
        user.set_password(request.data.get("password"))

    user.save()

    profile, _ = UserProfile.objects.get_or_create(user=user)

    profile.zone = Zone.objects.filter(id=request.data.get("zone")).first()
    requested_plantation = TreeCategory.objects.filter(id=request.data.get("plantation")).first()
    # Keep plantation consistent with selected zone.
    profile.plantation = profile.zone.plantation if profile.zone else requested_plantation
    profile.organ = Organ.objects.filter(id=request.data.get("organ")).first()
    profile.save()

    return Response({"message": "User updated"})


from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_user(request, user_id):
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return Response({"error": "User not found"}, status=404)

    if user.is_superuser:
        return Response({"error": "Cannot delete Super Admin"}, status=403)

    user.delete()
    return Response({"message": "User deleted successfully"}, status=200)


# ==================================
# ORGAN
# ==================================
class OrganViewSet(viewsets.ModelViewSet):
    queryset = Organ.objects.all()
    serializer_class = OrganSerializer