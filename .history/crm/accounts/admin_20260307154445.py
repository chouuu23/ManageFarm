from django.contrib import admin
from .models import (
    ZoneCategory,
    TreeCategory,
    Zone,
    Tree,
    Branch,
    ChildBranch,
    Fruit
)


# ==================================
# Branch Admin
# ==================================

class BranchAdmin(admin.ModelAdmin):
    list_display = ("branch_number", "tree", "fruit_count")
    list_filter = ("tree",)


# ==================================
# Child Branch Admin
# ==================================

class ChildBranchAdmin(admin.ModelAdmin):
    list_display = ("child_number", "branch", "fruit_count")
    list_filter = ("branch",)


# ==================================
# Fruit Admin
# ==================================

class FruitAdmin(admin.ModelAdmin):
    list_display = (
        "fruit_number",
        "child_branch",
        "start_date",
        "ripening_date",
        "harvest_status",
        "is_ready_for_harvest"
    )

    list_filter = (
        "harvest_status",
        "child_branch"
    )

    search_fields = (
        "fruit_number",
    )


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