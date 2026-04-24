from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    ZoneViewSet,
    TreeViewSet,
    BranchViewSet,
    ChildBranchViewSet,
    FruitViewSet,
    harvest_alert,
    register,
    login
)

router = DefaultRouter()
router.register(r'zones', ZoneViewSet)
router.register(r'trees', TreeViewSet)
router.register(r'branches', BranchViewSet)
router.register(r'child-branches', ChildBranchViewSet)
router.register(r'fruits', FruitViewSet)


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