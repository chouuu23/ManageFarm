from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import (
    ZoneCategory,
    TreeCategory,
    Zone,
    Tree,
    Branch,
    ChildBranch,
    Fruit,
    UserProfile,Organ
)

# ==================================
# 🔥 USER PROFILE INLINE
# ==================================

class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False


# ==================================
# 🔥 EXTEND USER ADMIN
# ==================================

class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)

    list_display = ("username", "email", "get_role", "get_zone", "get_plantation")

    def get_role(self, obj):
        return obj.userprofile.role if hasattr(obj, "userprofile") else "-"
    get_role.short_description = "Role"

    def get_zone(self, obj):
        if hasattr(obj, "userprofile") and obj.userprofile.zone:
            return obj.userprofile.zone.name
        return "-"
    get_zone.short_description = "Zone"

    def get_plantation(self, obj):
        if hasattr(obj, "userprofile") and obj.userprofile.zone:
            return obj.userprofile.zone.plantation.name
        return "-"
    get_plantation.short_description = "Plantation"


# unregister default User
admin.site.unregister(User)

# register custom User
admin.site.register(User, UserAdmin)


# ==================================
# 🔥 ZONE ADMIN (FIXED DISPLAY)
# ==================================

@admin.register(Zone)
class ZoneAdmin(admin.ModelAdmin):
    list_display = ("name", "plantation")
    list_filter = ("plantation",)
    search_fields = ("name",)

    def __str__(self):
        return f"{self.plantation.name} - Zone {self.name}"


# ==================================
# TREE ADMIN
# ==================================

@admin.register(Tree)
class TreeAdmin(admin.ModelAdmin):
    list_display = ("id", "tree_number", "zone", "category", "planted_date")
    list_filter = ("zone", "category")


# ==================================
# BRANCH ADMIN
# ==================================

@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "tree",
        "branch_number",
        "grafting_date",
        "fruit_count"
    )


# ==================================
# CHILD BRANCH ADMIN
# ==================================

@admin.register(ChildBranch)
class ChildBranchAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "branch",
        "child_number",
        "grafting_date",
        "fruit_count"
    )


# ==================================
# FRUIT ADMIN
# ==================================

@admin.register(Fruit)
class FruitAdmin(admin.ModelAdmin):
    list_display = (
        "fruit_number",
        "child_branch",
        "start_date",
        "ripening_days",
        "ripening_date",
        "harvest_status",
    )

    readonly_fields = ("ripening_date",)


# ==================================
# OTHER MODELS
# ==================================

admin.site.register(ZoneCategory)
admin.site.register(TreeCategory)
admin.site.register(Organ)