from django.contrib import admin
from .models import Zone, Tree, Branch, Fruit


from django.contrib import admin
from .models import ZoneCategory, TreeCategory, Zone, Tree

class BranchAdmin(admin.ModelAdmin):
    list_display = ("branch_number", "tree", "fruit_count")

admin.site.register(ZoneCategory)
admin.site.register(TreeCategory)

admin.site.register(Zone)
admin.site.register(Tree)
admin.site.register(Branch,BranchAdmin)
admin.site.register(Fruit)