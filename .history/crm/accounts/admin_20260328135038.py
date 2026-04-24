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
from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import UserProfile


# Inline Profile inside User
class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False


# Extend User Admin
class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)

    list_display = ('username', 'email', 'get_role', 'get_zone', 'get_plantation', 'get_organ')

    def get_role(self, obj):
        return getattr(obj.userprofile, 'role', '-')
    get_role.short_description = 'Role'

    def get_zone(self, obj):
        return getattr(obj.userprofile.zone, 'name', '-')
    get_zone.short_description = 'Zone'

    def get_plantation(self, obj):
        return getattr(obj.userprofile.plantation, 'name', '-')
    get_plantation.short_description = 'Plantation'

    def get_organ(self, obj):
        return getattr(obj.userprofile.organ, 'name', '-')
    get_organ.short_description = 'Organ'




# unregister default User
admin.site.unregister(User)

# register custom User
admin.site.register(User, UserAdmin)


# ==================================
# 🔥 ZONE ADMIN (FIXED DISPLAY)
# ==================================

from django.contrib import admin
from .models import TreeCategory, ZoneCategory, Zone


@admin.register(TreeCategory)
class TreeCategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")


@admin.register(ZoneCategory)
class ZoneCategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "plantation")
    list_filter = ("plantation",)


@admin.register(Zone)
class ZoneAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "plantation", "category")
    list_filter = ("plantation", "category")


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