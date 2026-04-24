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
    login
)

# ======================
# ROUTER
# ======================
router = DefaultRouter()

router.register(r'zones', ZoneViewSet, basename='zone')
router.register(r'trees', TreeViewSet, basename='tree')
router.register(r'branches', BranchViewSet, basename='branch')
router.register(r'child-branches', ChildBranchViewSet, basename='childbranch')
router.register(r'fruits', FruitViewSet, basename='fruit')
router.register(r'tree-categories', TreeCategoryViewSet, basename='treecategory')


# ======================
# URL PATTERNS
# ======================
urlpatterns = [

    # ======================
    # API ROOT (ALL VIEWSETS)
    # ======================
    path('api/', include(router.urls)),

    # ======================
    # AUTH
    # ======================
    path('api/register/', register),
    path('api/login/', login),
    path('api/token/refresh/', TokenRefreshView.as_view()),

    # ======================
    # HARVEST ALERT
    # ======================
    path('api/harvest-alert/', harvest_alert),
]