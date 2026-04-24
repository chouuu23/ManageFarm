from urllib import request

from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils import timezone

from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from .models import Organ
from .serializers import  OrganSerializer
from .models import TreeCategory
from .serializers import TreeCategorySerializer
from .models import (
    Zone, Tree, Branch, ChildBranch, Fruit,
    UserProfile, TreeCategory
)

from .serializers import (
    ZoneSerializer,
    TreeSerializer,
    BranchSerializer,
    ChildBranchSerializer,
    FruitSerializer,
    TreeCategorySerializer
)

# ==================================
# HELPER (SAFE PROFILE)
# ==================================
def get_user_profile(user):
    try:
        return UserProfile.objects.get(user=user)
    except UserProfile.DoesNotExist:
        return None


# ==================================
# AUTH APIs
# ==================================

from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from .models import UserProfile, Zone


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

        # ================= VALIDATION =================
        if not username or not password:
            return Response({"error": "Username and password required"}, status=400)

        if User.objects.filter(username=username).exists():
            return Response({"error": "Username already exists"}, status=400)

        if role not in ["admin", "worker"]:
            return Response({"error": "Invalid role"}, status=400)

        # ================= GET ZONE =================
        zone = None
        if zone_id:
            try:
                zone = Zone.objects.get(id=int(zone_id))
            except:
                return Response({"error": "Invalid zone"}, status=400)

        # ================= GET PLANTATION =================
        plantation = None
        if plantation_id:
            try:
                plantation = TreeCategory.objects.get(id=int(plantation_id))
            except:
                return Response({"error": "Invalid plantation"}, status=400)

        # ================= GET ORGAN =================
        organ = None
        if organ_id:
            try:
                organ = Organ.objects.get(id=int(organ_id))
            except:
                return Response({"error": "Invalid organ"}, status=400)

        # ================= CREATE USER =================
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # ================= ROLE =================
        if role == "admin":
            user.is_staff = True
            user.is_superuser = True
        else:
            user.is_staff = True
            user.is_superuser = False

        user.save()

        # ================= PROFILE =================
        profile, created = UserProfile.objects.get_or_create(user=user)

        profile.zone = zone
        profile.plantation = plantation   # ✅ FIX
        profile.organ = organ             # ✅ FIX
        profile.role = role
        profile.save()

        # ================= TOKEN =================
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


@api_view(['GET'])
def my_profile(request):
    user = request.user
    profile = get_user_profile(user)

    return Response({
        "username": user.username,
        "role": profile.role if profile else "worker",
        "zone": profile.zone.name if profile and profile.zone else None,
        "plantation": profile.plantation.name if profile and profile.plantation else None,
        "organ": profile.organ.name if profile and profile.organ else None,
    })
@api_view(['POST'])
def login(request):
    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(username=username, password=password)

    if user is None:
        return Response({"error": "Invalid credentials"}, status=401)

    refresh = RefreshToken.for_user(user)

    # ✅ GET PROFILE SAFELY
    profile = None
    try:
        profile, _ = UserProfile.objects.get_or_create(user=user)
    except UserProfile.DoesNotExist:
        profile = None

    return Response({
    "message": "Login successful",
    "access": str(refresh.access_token),
    "refresh": str(refresh),

    # ✅ ADD THESE (THIS FIXES "undefined")
    "username": user.username,
    "role": profile.role if profile else "worker",
    "zone_name": profile.zone.name if profile and profile.zone else None,

    # ✅ KEEP THESE
    "is_admin": user.is_superuser,
    "zone": profile.zone.id if profile and profile.zone else None
})


# ==================================
# TREE CATEGORY API (NEW ✅)
# ==================================

from rest_framework.permissions import AllowAny

class TreeCategoryViewSet(viewsets.ModelViewSet):
    queryset = TreeCategory.objects.all().order_by("name")  # ✅ sorted
    serializer_class = TreeCategorySerializer
    permission_classes = [AllowAny]  # ✅ allow dropdown access

# ==================================
# ZONE API
# ==================================
class ZoneViewSet(viewsets.ModelViewSet):
    serializer_class = ZoneSerializer
    permission_classes = []   # allow public access

    def get_queryset(self):
        user = self.request.user
        queryset = Zone.objects.all().order_by("id")

        # ================= FILTER BY PLANTATION =================
        plantation_id = self.request.query_params.get("plantation")
        if plantation_id:
            queryset = queryset.filter(plantation_id=plantation_id)

        # ================= ACCESS CONTROL =================

        # ✅ NOT LOGGED IN → return filtered/all zones
        if not user.is_authenticated:
            return queryset

        # ✅ ADMIN → see all filtered zones
        if user.is_superuser:
            return queryset

        # ✅ STAFF → only their zone (but still respect plantation filter)
        profile = get_user_profile(user)
        if not profile or not profile.zone:
            return Zone.objects.none()

        return queryset.filter(id=profile.zone.id)


@api_view(['PUT', 'DELETE'])
def update_user(request, user_id):
    try:
        user = User.objects.get(id=user_id)

        # ❌ prevent editing super admin
        if user.is_superuser:
            return Response({"error": "Cannot modify Super Admin"}, status=403)

        # ================= DELETE =================
        if request.method == "DELETE":
            user.delete()
            return Response({"message": "User deleted"})

        # ================= UPDATE =================
        username = request.data.get("username")
        email = request.data.get("email")
        password = request.data.get("password")

        zone_id = request.data.get("zone")
        plantation_id = request.data.get("plantation")
        organ_id = request.data.get("organ")

        # ✅ update basic info
        user.username = username
        user.email = email

        if password:
            user.set_password(password)

        user.save()

        # ✅ SAFE PROFILE
        profile, _ = UserProfile.objects.get_or_create(user=user)

        # ✅ SAFE ZONE
        if zone_id and zone_id != "":
            try:
                profile.zone = Zone.objects.get(id=int(zone_id))
            except:
                pass

        # ✅ SAFE PLANTATION
        if plantation_id and plantation_id != "":
            try:
                profile.plantation = TreeCategory.objects.get(id=int(plantation_id))
            except:
                pass

        # ✅ SAFE ORGAN
        if organ_id and organ_id != "":
            try:
                profile.organ = Organ.objects.get(id=int(organ_id))
            except:
                pass

        profile.save()

        return Response({"message": "User updated"})

    except Exception as e:
        print("🔥 UPDATE USER ERROR:", e)
        return Response({"error": str(e)}, status=500)
# ==================================
# TREE API
# ==================================

class TreeViewSet(viewsets.ModelViewSet):
    serializer_class = TreeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        queryset = Tree.objects.select_related(
            "zone", "category"
        ).all().order_by("tree_number")

        if user.is_superuser:
            return queryset

        profile = get_user_profile(user)
        if not profile:
            return Tree.objects.none()

        return queryset.filter(zone=profile.zone)

    def perform_create(self, serializer):
        user = self.request.user

        if user.is_superuser:
            serializer.save()
        else:
            profile = get_user_profile(user)
            serializer.save(zone=profile.zone)

    def perform_update(self, serializer):
        user = self.request.user
        instance = self.get_object()

        if not user.is_superuser:
            profile = get_user_profile(user)
            if instance.zone != profile.zone:
                raise PermissionDenied("You cannot edit this tree")

        serializer.save()

    def perform_destroy(self, instance):
        user = self.request.user

        if not user.is_superuser:
            profile = get_user_profile(user)
            if instance.zone != profile.zone:
                raise PermissionDenied("You cannot delete this tree")

        instance.delete()


# ==================================
# BRANCH API
# ==================================

class BranchViewSet(viewsets.ModelViewSet):
    serializer_class = BranchSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        queryset = Branch.objects.select_related("tree").all().order_by("branch_number")

        if user.is_superuser:
            return queryset

        profile = get_user_profile(user)
        if not profile:
            return Branch.objects.none()

        return queryset.filter(tree__zone=profile.zone)


# ==================================
# CHILD BRANCH API
# ==================================

class ChildBranchViewSet(viewsets.ModelViewSet):
    serializer_class = ChildBranchSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        queryset = ChildBranch.objects.select_related(
            "branch",
            "branch__tree"
        ).all().order_by("child_number")

        if user.is_superuser:
            return queryset

        profile = get_user_profile(user)
        if not profile:
            return ChildBranch.objects.none()

        return queryset.filter(branch__tree__zone=profile.zone)


# ==================================
# FRUIT API
# ==================================
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.utils import timezone

from .models import Fruit
from .serializers import FruitSerializer

class FruitViewSet(viewsets.ModelViewSet):
    serializer_class = FruitSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        queryset = Fruit.objects.select_related(
            "child_branch",
            "child_branch__branch",
            "child_branch__branch__tree",
            "child_branch__branch__tree__zone"
        ).all().order_by("ripening_date")

        # ✅ Admin sees all
        if user.is_superuser:
            return queryset

        # ✅ FIXED (IMPORTANT)
        profile = get_user_profile(user)

        if not profile or not profile.zone:
            return Fruit.objects.none()

        return queryset.filter(
            child_branch__branch__tree__zone=profile.zone
        )

    # ✅ AUTO UPDATE STATUS
    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()

        today = timezone.now().date()

        for fruit in queryset:
            if (
                fruit.ripening_date and
                today >= fruit.ripening_date and
                fruit.harvest_status != "harvested" and
                fruit.harvest_status != "ready"
            ):
                fruit.harvest_status = "ready"
                fruit.save(update_fields=["harvest_status"])

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

# ==================================
# HARVEST ALERT API
# ==================================

@api_view(['GET'])
def harvest_alert(request):
    today = timezone.now().date()

    fruits = Fruit.objects.select_related(
        "child_branch",
        "child_branch__branch",
        "child_branch__branch__tree",
        "child_branch__branch__tree__zone"
    ).filter(
        ripening_date__lte=today
    ).exclude(
        harvest_status="harvested"
    )

    if not request.user.is_superuser:
        profile = get_user_profile(request.user)
        if profile:
            fruits = fruits.filter(
                child_branch__branch__tree__zone=profile.zone
            )

    serializer = FruitSerializer(fruits, many=True)

    return Response({
        "today": today,
        "count": fruits.count(),
        "fruits_ready": serializer.data
    })


# your_app/views.py

from django.contrib.auth.models import User
from rest_framework.response import Response
@api_view(['GET', 'DELETE'])
def get_users(request, user_id=None):

    # ── DELETE ──
    if request.method == 'DELETE':
        try:
            user = User.objects.get(id=user_id)
            if user.is_superuser:
                return Response({"error": "Cannot delete Super Admin"}, status=403)
            user.delete()
            return Response({"message": "User deleted"}, status=200)
        except User.DoesNotExist:
            return Response({"error": "User not found"}, status=404)

    # ── GET (list all) ──
    users = User.objects.all()
    data = []
    for user in users:
        profile = getattr(user, 'userprofile', None)
        role        = profile.role        if profile else "worker"
        zone        = profile.zone        if profile and profile.zone        else None
        organ       = profile.organ       if profile and profile.organ       else None
        plantation  = profile.plantation  if profile and profile.plantation  else None

        if role == "admin" and user.is_superuser:
            role_display = "Super Admin"
        elif role == "admin":
            role_display = "Admin"
        elif role == "manager":
            role_display = "Manager"
        else:
            role_display = "Worker"

        data.append({
            "id":              user.id,
            "username":        user.username,
            "email":           user.email,
            "role":            role_display,
            "zone":            zone.name        if zone        else "—",
            "zone_id":         zone.id          if zone        else None,
            "organ":           organ.name       if organ       else "—",
            "organ_id":        organ.id         if organ       else None,
            "plantation":      plantation.name  if plantation  else "—",
            "plantation_id":   plantation.id    if plantation  else None,
        })
    return Response(data)


    
from django.contrib.auth.models import User
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['DELETE'])
def delete_user(request, user_id):
    try:
        user = User.objects.get(id=user_id)

        # ❌ prevent deleting super admin
        if user.is_superuser:
            return Response({"error": "Cannot delete Super Admin"}, status=403)

        user.delete()
        return Response({"message": "User deleted"}, status=200)

    except User.DoesNotExist:
        return Response({"error": "User not found"}, status=404)
    

class OrganViewSet(viewsets.ModelViewSet):
    queryset = Organ.objects.all()
    serializer_class = OrganSerializer