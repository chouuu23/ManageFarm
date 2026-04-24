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
    UserProfile,
    Organ
)


# ==================================
# 🔥 USER PROFILE INLINE
# ==================================

class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False


# ==================================
# 🔥 CUSTOM USER ADMIN
# ==================================

class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)

    list_display = (
        'username',
        'email',
        'get_role',
        'get_zone',
        'get_plantation',
        'get_organ'
    )

    def get_role(self, obj):
        return getattr(obj.userprofile, 'role', '-')
    get_role.short_description = 'Role'

    def get_zone(self, obj):
        profile = getattr(obj, 'userprofile', None)
        return getattr(profile.zone, 'name', '-') if profile and profile.zone else '-'
    get_zone.short_description = 'Zone'

    def get_plantation(self, obj):
        profile = getattr(obj, 'userprofile', None)
        return getattr(profile.plantation, 'name', '-') if profile and profile.plantation else '-'
    get_plantation.short_description = 'Plantation'

    def get_organ(self, obj):
        profile = getattr(obj, 'userprofile', None)
        return getattr(profile.organ, 'name', '-') if profile and profile.organ else '-'
    get_organ.short_description = 'Organ'


# unregister default User
admin.site.unregister(User)

# register custom User
admin.site.register(User, UserAdmin)


# ==================================
# 🌱 TREE CATEGORY ADMIN
# ==================================

@admin.register(TreeCategory)
class TreeCategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")


# ==================================
# 🌿 ZONE CATEGORY ADMIN
# ==================================

@admin.register(ZoneCategory)
class ZoneCategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "plantation")
    list_filter = ("plantation",)


# ==================================
# 🌳 ZONE ADMIN
# ==================================

@admin.register(Zone)
class ZoneAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "plantation", "category")
    list_filter = ("plantation", "category")


# ==================================
# 🌲 TREE ADMIN
# ==================================

@admin.register(Tree)
class TreeAdmin(admin.ModelAdmin):
    list_display = ("id", "tree_number", "zone", "category", "planted_date")
    list_filter = ("zone", "category")


# ==================================
# 🌴 BRANCH ADMIN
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
# 🌿 CHILD BRANCH ADMIN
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
# 🍎 FRUIT ADMIN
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
# 🧩 ORGAN ADMIN
# ==================================

@admin.register(Organ)
class OrganAdmin(admin.ModelAdmin):
    list_display = ("id", "name")