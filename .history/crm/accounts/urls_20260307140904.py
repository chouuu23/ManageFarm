from django.urls import path, include
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('register/', register),
    path('login/', login),
    path('token/refresh/', TokenRefreshView.as_view()),
]
from rest_framework.routers import DefaultRouter
from .views import (
    ZoneViewSet,
    TreeViewSet,
    BranchViewSet,
    FruitViewSet,
    harvest_alert,
    register,
    login,
    TokenRefreshView
)

router = DefaultRouter()
router.register(r'zones', ZoneViewSet)
router.register(r'trees', TreeViewSet)
router.register(r'branches', BranchViewSet)
router.register(r'fruits', FruitViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('harvest-alert/', harvest_alert),
    path('register/', register),
    path('login/', login),
    path('token/refresh/', TokenRefreshView.as_view()),
]