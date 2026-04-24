from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    ZoneViewSet,
    TreeViewSet,
    BranchViewSet,
    ChildBranchViewSet,
    FruitViewSet,
    TreeCategoryViewSet,   # ✅ ADD THIS
    harvest_alert,
    register,
    login
)

router = DefaultRouter()

# ======================
# API ROUTES
# ======================

router.register(r'zones', ZoneViewSet, basename='zone')
router.register(r'trees', TreeViewSet, basename='tree')
router.register(r'branches', BranchViewSet, basename='branch')
router.register(r'child-branches', ChildBranchViewSet, basename='childbranch')
router.register(r'fruits', FruitViewSet, basename='fruit')

# ✅ NEW CATEGORY ROUTE
router.register(r'tree-categories', TreeCategoryViewSet, basename='treecategory')


urlpatterns = [

    # ======================
    # API ROUTER
    # ======================
    path('', include(router.urls)),

    # ======================
    # AUTH
    # ======================
    path('register/', register),
    path('login/', login),
    path('token/refresh/', TokenRefreshView.as_view()),

    # ======================
    # HARVEST ALERT
    # ======================
    path('harvest-alert/', harvest_alert),
]