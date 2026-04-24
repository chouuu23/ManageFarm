from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta


# ==================================
# ORGAN
# ==================================
class Organ(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# ==================================
# TREE CATEGORY (Apple, Grape, etc.)
# ==================================
class TreeCategory(models.Model):
    name = models.CharField(max_length=100)
    icon = models.ImageField(upload_to="categories/", null=True, blank=True)

    def __str__(self):
        return self.name


# ==================================
# ZONE (A, B, C, D)  ✅ FIXED
# ==================================
class Zone(models.Model):
    name = models.CharField(max_length=1, unique=True)  # A, B, C, D

    def __str__(self):
        return f"Zone {self.name}"


# ==================================
# USER PROFILE
# ==================================
class UserProfile(models.Model):

    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('worker', 'Worker'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    zone = models.ForeignKey(
        Zone,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    organ = models.ForeignKey(
        Organ,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    plantation = models.ForeignKey(   # optional info only
        TreeCategory,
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


# ==================================
# TREE  ✅ FIXED STRUCTURE
# ==================================
class Tree(models.Model):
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

    def __str__(self):
        return f"Tree {self.tree_number} (Zone {self.zone.name} - {self.category.name})"


# ==================================
# BRANCH
# ==================================
class Branch(models.Model):
    tree = models.ForeignKey(
        Tree,
        on_delete=models.CASCADE,
        related_name="branches"
    )

    branch_number = models.IntegerField()
    grafting_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Branch {self.branch_number} - Tree {self.tree.tree_number}"


# ==================================
# CHILD BRANCH
# ==================================
class ChildBranch(models.Model):
    branch = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        related_name="child_branches"
    )

    child_number = models.IntegerField()
    grafting_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Child {self.child_number} - Branch {self.branch.branch_number}"


# ==================================
# FRUIT (your logic kept ✅)
# ==================================
class Fruit(models.Model):

    STATUS_CHOICES = [
        ('growing', 'Growing'),
        ('ready', 'Ready'),
        ('harvested', 'Harvested'),
    ]

    child_branch = models.ForeignKey(
        ChildBranch,
        on_delete=models.CASCADE,
        related_name="fruits"
    )

    fruit_number = models.IntegerField(null=True, blank=True)

    start_date = models.DateField()
    ripening_days = models.IntegerField(default=120)
    ripening_date = models.DateField(blank=True, null=True)

    harvest_status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="growing"
    )

    def save(self, *args, **kwargs):

        # Auto number
        if not self.fruit_number:
            last = Fruit.objects.filter(child_branch=self.child_branch)\
                .order_by("-fruit_number").first()
            self.fruit_number = (last.fruit_number + 1) if last else 1

        # Calculate ripening date
        if self.start_date:
            self.ripening_date = self.start_date + timedelta(days=self.ripening_days)

        # Auto status
        if self.ripening_date and timezone.now().date() >= self.ripening_date:
            if self.harvest_status != "harvested":
                self.harvest_status = "ready"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"Fruit {self.fruit_number}"