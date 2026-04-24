from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    ZoneViewSet,
    ZoneCategoryViewSet,   # ✅ ADD THIS
    TreeViewSet,
    BranchViewSet,
    ChildBranchViewSet,
    FruitViewSet,
    TreeCategoryViewSet,
    OrganViewSet,
    harvest_alert,
    register,
    login,
    get_users,
    delete_user,
    update_user,
    my_profile
)

# ==================================
# ROUTER
# ==================================
router = DefaultRouter()

router.register(r'zones', ZoneViewSet, basename='zone')
router.register(r'zone-categories', ZoneCategoryViewSet, basename='zonecategory')  # ✅ NEW
router.register(r'organs', OrganViewSet)
router.register(r'trees', TreeViewSet, basename='tree')
router.register(r'branches', BranchViewSet, basename='branch')
router.register(r'child-branches', ChildBranchViewSet, basename='childbranch')
router.register(r'fruits', FruitViewSet, basename='fruit')
router.register(r'tree-categories', TreeCategoryViewSet, basename='treecategory')


# ==================================
# URL PATTERNS
# ==================================
urlpatterns = [

    # 🔹 API ROUTER
    path('', include(router.urls)),

    # 🔹 AUTH
    path('register/', register),
    path('login/', login),
    path('token/refresh/', TokenRefreshView.as_view()),

    # 🔹 PROFILE
    path("my-profile/", my_profile),

    # 🔹 HARVEST
    path('harvest-alert/', harvest_alert),

    # 🔹 USERS (CLEAN STRUCTURE)
    path('users/', get_users, name='get-users'),                  # GET all
    path('users/<int:user_id>/', get_users, name='user-detail'),  # GET one
    path('users/<int:user_id>/update/', update_user, name='update-user'),  # PUT
    path('users/<int:user_id>/delete/', delete_user, name='delete-user'),  # DELETE
]