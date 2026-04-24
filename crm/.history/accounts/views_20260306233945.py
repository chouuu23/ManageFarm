from rest_framework import viewsets
from django.utils import timezone
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Zone, Tree, Branch, Fruit
from .serializers import (
    ZoneSerializer,
    TreeSerializer,
    BranchSerializer,
    FruitSerializer
)


class ZoneViewSet(viewsets.ModelViewSet):
    queryset = Zone.objects.all()
    serializer_class = ZoneSerializer


class TreeViewSet(viewsets.ModelViewSet):
    queryset = Tree.objects.all()
    serializer_class = TreeSerializer


class BranchViewSet(viewsets.ModelViewSet):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer


class FruitViewSet(viewsets.ModelViewSet):
    queryset = Fruit.objects.all()
    serializer_class = FruitSerializer


# Harvest Alert API
@api_view(['GET'])
def harvest_alert(request):
    today = timezone.now().date()

    fruits = Fruit.objects.filter(
        ripening_date__lte=today
    ).exclude(harvest_status='harvested')

    serializer = FruitSerializer(fruits, many=True)

    return Response(serializer.data)