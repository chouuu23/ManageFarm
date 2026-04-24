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