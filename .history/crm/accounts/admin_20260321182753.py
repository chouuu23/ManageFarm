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
    UserProfile   # ✅ ADD THIS
)

# ==================================
# 🔥 USER PROFILE INLINE (NEW)
# ==================================

class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False


# ==================================
# 🔥 EXTEND USER ADMIN (NEW)
# ==================================

class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)


# 👉 unregister default User
admin.site.unregister(User)

# 👉 register new User with profile
admin.site.register(User, UserAdmin)


# ==================================
# Branch Admin
# ==================================

class BranchAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "tree",
        "branch_number",
        "grafting_date",
        "fruit_count"
    )


# ==================================
# Child Branch Admin
# ==================================

class ChildBranchAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "branch",
        "child_number",
        "grafting_date",
        "fruit_count"
    )


# ==================================
# Fruit Admin
# ==================================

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
# REGISTER MODELS
# ==================================

admin.site.register(ZoneCategory)
admin.site.register(TreeCategory)

admin.site.register(Zone)
admin.site.register(Tree)

admin.site.register(Branch, BranchAdmin)
admin.site.register(ChildBranch, ChildBranchAdmin)

admin.site.register(Fruit, FruitAdmin)