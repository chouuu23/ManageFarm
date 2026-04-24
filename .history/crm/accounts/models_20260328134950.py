from django.db import models
from django.utils import timezone
from datetime import timedelta

from django.contrib.auth.models import User





class Organ(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    


class UserProfile(models.Model):

    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('worker', 'Worker'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    zone = models.ForeignKey(
        'Zone',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    organ = models.ForeignKey(
        'Organ',   # ✅ FIXED
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    plantation = models.ForeignKey(
        'TreeCategory',   # ✅ your plantation
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='worker'
    )

    def __str__(self):
        return f"{self.user.username} - {self.role}"
# =====================================================
# Zone Category
# =====================================================

from django.db import models
from django.core.exceptions import ValidationError


# =====================================================
# Tree Category (Plantation)
# =====================================================
class TreeCategory(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Tree Category"
        verbose_name_plural = "Tree Categories"

    def __str__(self):
        return self.name


# =====================================================
# Zone Category
# =====================================================
class ZoneCategory(models.Model):
    id = models.BigAutoField(primary_key=True)

    name = models.CharField(max_length=100)

    plantation = models.ForeignKey(
        TreeCategory,
        on_delete=models.CASCADE,
        related_name='zone_categories'
    )

    class Meta:
        verbose_name = "Zone Category"
        verbose_name_plural = "Zone Categories"

    def __str__(self):
        return f"{self.name} ({self.plantation.name})"


# =====================================================
# Zone
# =====================================================
class Zone(models.Model):

    ZONE_CHOICES = [
        ('A', 'Zone A'),
        ('B', 'Zone B'),
        ('C', 'Zone C'),
        ('D', 'Zone D'),
    ]

    plantation = models.ForeignKey(
        TreeCategory,
        on_delete=models.CASCADE,
        related_name='zones'
    )

    category = models.ForeignKey(
        ZoneCategory,
        on_delete=models.CASCADE,
        related_name='zones'
    )

    name = models.CharField(
        max_length=1,
        choices=ZONE_CHOICES
    )

    class Meta:
        unique_together = ('plantation', 'name')
        ordering = ['plantation', 'name']

    def clean(self):
        # ✅ ensure category belongs to same plantation
        if self.category.plantation != self.plantation:
            raise ValidationError(
                "Zone category must belong to the same plantation"
            )

    def save(self, *args, **kwargs):
        self.clean()  # enforce validation
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Zone {self.name} - {self.category.name} ({self.plantation.name})"
# =====================================================
# Tree
# =====================================================

class Tree(models.Model):

    id = models.BigAutoField(primary_key=True)

    zone = models.ForeignKey(
        Zone,
        on_delete=models.CASCADE,
        related_name="trees"
    )

    category = models.ForeignKey(
        TreeCategory,
        on_delete=models.CASCADE,
        related_name="trees"
    )

    tree_number = models.IntegerField()

    planted_date = models.DateField(null=True, blank=True)

    image = models.ImageField(
        upload_to="trees/",
        null=True,
        blank=True
    )

    class Meta:
        ordering = ["tree_number"]
        verbose_name = "Tree"
        verbose_name_plural = "Trees"

    def __str__(self):
        return f"Tree {self.tree_number} ({self.zone.plantation.name} - Zone {self.zone.name})"


# =====================================================
# Branch
# =====================================================

# =====================================================
# Branch
# =====================================================

class Branch(models.Model):

    id = models.BigAutoField(primary_key=True)

    tree = models.ForeignKey(
        Tree,
        on_delete=models.CASCADE,
        related_name="branches"
    )

    branch_number = models.IntegerField()

    grafting_date = models.DateField(
        null=True,
        blank=True,
        help_text="Date when the branch was grafted"
    )

    image = models.ImageField(
        upload_to="branches/",
        null=True,
        blank=True
    )

    class Meta:
        verbose_name = "Branch"
        verbose_name_plural = "Branches"
        ordering = ["branch_number"]

    def fruit_count(self):
        return Fruit.objects.filter(child_branch__branch=self).count()

    fruit_count.short_description = "Number of Fruits"

    def __str__(self):
        return f"Branch {self.branch_number} - Tree {self.tree.tree_number} ({self.tree.zone.plantation.name} - Zone {self.tree.zone.name})"

# =====================================================
# Child Branch
# =====================================================
# =====================================================
# Child Branch
# =====================================================

class ChildBranch(models.Model):

    id = models.BigAutoField(primary_key=True)

    branch = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        related_name="child_branches"
    )

    child_number = models.IntegerField()

    grafting_date = models.DateField(
        null=True,
        blank=True,
        help_text="Date when this child branch was grafted"
    )

    image = models.ImageField(
        upload_to="child_branches/",
        null=True,
        blank=True
    )

    class Meta:
        verbose_name = "Child Branch"
        verbose_name_plural = "Child Branches"
        ordering = ["child_number"]

    def fruit_count(self):
        return self.fruits.count()

    fruit_count.short_description = "Number of Fruits"

    def __str__(self):
        return f"Child {self.child_number} - Branch {self.branch.branch_number} - Tree {self.branch.tree.tree_number} ({self.branch.tree.zone.plantation.name})"
# =====================================================
# Fruit
# =====================================================
from django.db import models
from datetime import timedelta
from django.utils import timezone


class Fruit(models.Model):

    id = models.BigAutoField(primary_key=True)

    STATUS_CHOICES = [
        ('growing', 'Growing'),
        ('ready', 'Ready for Harvest'),
        ('harvested', 'Harvested'),
    ]

    child_branch = models.ForeignKey(
        'ChildBranch',
        on_delete=models.CASCADE,
        related_name="fruits"
    )

    fruit_number = models.IntegerField(
        verbose_name="Fruit No",
        null=True,
        blank=True
    )

    start_date = models.DateField()

    ripening_days = models.IntegerField(default=120)

    ripening_date = models.DateField(blank=True, null=True)

    harvest_status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="growing"
    )

    class Meta:
        unique_together = ("child_branch", "fruit_number")
        ordering = ["fruit_number"]
        verbose_name = "Fruit"
        verbose_name_plural = "Fruits"

    def save(self, *args, **kwargs):

        # ✅ Auto assign fruit number per child branch
        if not self.fruit_number:
            last_fruit = Fruit.objects.filter(
                child_branch=self.child_branch
            ).order_by("-fruit_number").first()

            if last_fruit:
                self.fruit_number = last_fruit.fruit_number + 1
            else:
                self.fruit_number = 1

        # ✅ Calculate ripening date
        if self.start_date:
            self.ripening_date = self.start_date + timedelta(days=self.ripening_days)

        # ✅ AUTO STATUS UPDATE (MAIN GOAL)
        if self.ripening_date:
            today = timezone.now().date()

            if today >= self.ripening_date and self.harvest_status != "harvested":
                self.harvest_status = "ready"

        super().save(*args, **kwargs)

    def is_ready_for_harvest(self):
        if not self.ripening_date:
            return False

        return (
            self.ripening_date <= timezone.now().date()
            and self.harvest_status != "harvested"
        )

    def __str__(self):
        return f"Fruit {self.fruit_number} - ChildBranch {self.child_branch.child_number}"



    
