from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils import timezone

from .models import Zone, Tree, Branch, Fruit
from .serializers import (
    ZoneSerializer,
    TreeSerializer,
    BranchSerializer,
    FruitSerializer
)

from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.authtoken.models import Token

from .serializers import RegisterSerializer, LoginSerializer


# Register API
@api_view(['POST'])
def register(request):
    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        user = serializer.save()
        token = Token.objects.create(user=user)

        return Response({
            "message": "User created successfully",
            "token": token.key
        })

    return Response(serializer.errors)


# Login API
@api_view(['POST'])
def login(request):
    serializer = LoginSerializer(data=request.data)

    if serializer.is_valid():
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        user = authenticate(username=username, password=password)

        if user:
            token, created = Token.objects.get_or_create(user=user)

            return Response({
                "message": "Login successful",
                "token": token.key
            })

        return Response({"error": "Invalid credentials"})

    return Response(serializer.errors)


# ==============================
# Zone API
# ==============================
class ZoneViewSet(viewsets.ModelViewSet):
    queryset = Zone.objects.all().order_by("id")
    serializer_class = ZoneSerializer


# ==============================
# Tree API
# ==============================
class TreeViewSet(viewsets.ModelViewSet):
    queryset = Tree.objects.select_related("zone", "category").all().order_by("tree_number")
    serializer_class = TreeSerializer


# ==============================
# Branch API
# ==============================
class BranchViewSet(viewsets.ModelViewSet):
    queryset = Branch.objects.select_related("tree").all().order_by("branch_number")
    serializer_class = BranchSerializer


# ==============================
# Fruit API
# ==============================
class FruitViewSet(viewsets.ModelViewSet):
    queryset = Fruit.objects.select_related("branch", "branch__tree").all().order_by("ripening_date")
    serializer_class = FruitSerializer


# ==============================
# Harvest Alert API
# ==============================
@api_view(['GET'])
def harvest_alert(request):
    """
    Returns fruits that are ready for harvest
    """
    today = timezone.now().date()

    fruits = Fruit.objects.select_related(
        "branch",
        "branch__tree",
        "branch__tree__zone"
    ).filter(
        ripening_date__lte=today
    ).exclude(
        harvest_status='harvested'
    )

    serializer = FruitSerializer(fruits, many=True)

    return Response({
        "count": fruits.count(),
        "today": today,
        "fruits_ready": serializer.data
    })