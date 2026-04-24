from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    ZoneViewSet,
    TreeViewSet,
    BranchViewSet,
    ChildBranchViewSet,
    FruitViewSet,
    TreeCategoryViewSet,
    harvest_alert,
    register,
    login,get_users,delete_user,PlantationViewSet,OrganViewSet
)

router = DefaultRouter()



router.register(r'zones', ZoneViewSet, basename='zone')
router.register(r'plantations', PlantationViewSet)
router.register(r'organs', OrganViewSet)
router.register(r'trees', TreeViewSet, basename='tree')
router.register(r'branches', BranchViewSet, basename='branch')
router.register(r'child-branches', ChildBranchViewSet, basename='childbranch')
router.register(r'fruits', FruitViewSet, basename='fruit')
router.register(r'tree-categories', TreeCategoryViewSet, basename='treecategory')

urlpatterns = [
    path('', include(router.urls)),  # ✅ FIXED

    path('register/', register),
    path('login/', login),
    path('token/refresh/', TokenRefreshView.as_view()),
    path('harvest-alert/', harvest_alert),
    path('users/', get_users),
    path('users/<int:user_id>/', delete_user),
]