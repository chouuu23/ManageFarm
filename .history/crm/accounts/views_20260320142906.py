from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils import timezone
from .models import UserProfile

from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Zone, Tree, Branch, ChildBranch, Fruit
from .serializers import (
    ZoneSerializer,
    TreeSerializer,
    BranchSerializer,
    ChildBranchSerializer,
    FruitSerializer
)


# ==================================
# AUTH APIs
# ==================================

@api_view(['POST'])
def register(request):
    username = request.data.get("username")
    email = request.data.get("email")
    password = request.data.get("password")

    if User.objects.filter(username=username).exists():
        return Response({"error": "Username already exists"}, status=status.HTTP_400_BAD_REQUEST)

    user = User.objects.create_user(
        username=username,
        email=email,
        password=password
    )

    refresh = RefreshToken.for_user(user)

    return Response({
        "message": "User registered successfully",
        "access": str(refresh.access_token),
        "refresh": str(refresh)
    })


@api_view(['POST'])
def login(request):
    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(username=username, password=password)

    if user is None:
        return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

    refresh = RefreshToken.for_user(user)

    return Response({
        "message": "Login successful",
        "access": str(refresh.access_token),
        "refresh": str(refresh)
    })


# ==================================
# Zone API
# ==================================

class ZoneViewSet(viewsets.ModelViewSet):
    queryset = Zone.objects.all().order_by("id")
    serializer_class = ZoneSerializer


# ==================================
# Tree API
# ==================================

from rest_framework import viewsets
from .models import Tree
from .serializers import TreeSerializer


class TreeViewSet(viewsets.ModelViewSet):

    serializer_class = TreeSerializer

    def get_queryset(self):
        user = self.request.user

        queryset = Tree.objects.select_related(
            "zone",
            "category"
        ).all().order_by("tree_number")

        # 🔴 Admin sees all
        if user.is_superuser:
            return queryset

        # 🟢 Staff sees only their zone
        profile = UserProfile.objects.get(user=user)
        return queryset.filter(zone=profile.zone)

    def perform_create(self, serializer):
        user = self.request.user

        # 🔴 Admin can assign any zone
        if user.is_superuser:
            serializer.save()
        else:
            # 🟢 Force staff zone
            profile = UserProfile.objects.get(user=user)
            serializer.save(zone=profile.zone)


# ==================================
# Branch API
# ==================================

class BranchViewSet(viewsets.ModelViewSet):
    queryset = Branch.objects.select_related(
        "tree"
    ).all().order_by("branch_number")

    serializer_class = BranchSerializer


# ==================================
# Child Branch API
# ==================================

class ChildBranchViewSet(viewsets.ModelViewSet):
    queryset = ChildBranch.objects.select_related(
        "branch",
        "branch__tree"
    ).all().order_by("child_number")

    serializer_class = ChildBranchSerializer


# ==================================
# Fruit API
# ==================================

class FruitViewSet(viewsets.ModelViewSet):
    queryset = Fruit.objects.select_related(
        "child_branch",
        "child_branch__branch",
        "child_branch__branch__tree",
        "child_branch__branch__tree__zone"
    ).all().order_by("ripening_date")

    serializer_class = FruitSerializer


# ==================================
# Harvest Alert API
# ==================================

@api_view(['GET'])
def harvest_alert(request):
    """
    Return fruits ready for harvest
    """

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

    serializer = FruitSerializer(fruits, many=True)

    return Response({
        "today": today,
        "count": fruits.count(),
        "fruits_ready": serializer.data
    })