from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta


# =====================================================
# ORGAN
# =====================================================
class Organ(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# =====================================================
# TREE CATEGORY (PLANTATION)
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
# ZONE CATEGORY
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
# ZONE
# =====================================================
class Zone(models.Model):

    class ZoneName(models.TextChoices):
        A = 'A', 'Zone A'
        B = 'B', 'Zone B'
        C = 'C', 'Zone C'
        D = 'D', 'Zone D'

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
        choices=ZoneName.choices
    )

    class Meta:
        unique_together = ('plantation', 'name')
        ordering = ['plantation', 'name']

    def clean(self):
        if self.category.plantation != self.plantation:
            raise ValidationError(
                "Zone category must belong to the same plantation"
            )

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Zone {self.name} - {self.category.name} ({self.plantation.name})"


# =====================================================
# USER PROFILE
# =====================================================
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

    plantation = models.ForeignKey(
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


# =====================================================
# TREE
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

    def __str__(self):
        return f"Tree {self.tree_number} ({self.zone.plantation.name} - Zone {self.zone.name})"


# =====================================================
# BRANCH
# =====================================================
class Branch(models.Model):

    id = models.BigAutoField(primary_key=True)

    tree = models.ForeignKey(
        Tree,
        on_delete=models.CASCADE,
        related_name="branches"
    )

    branch_number = models.IntegerField()

    grafting_date = models.DateField(null=True, blank=True)

    image = models.ImageField(
        upload_to="branches/",
        null=True,
        blank=True
    )

    class Meta:
        ordering = ["branch_number"]

    def fruit_count(self):
        return Fruit.objects.filter(child_branch__branch=self).count()

    def __str__(self):
        return f"Branch {self.branch_number} - Tree {self.tree.tree_number}"


# =====================================================
# CHILD BRANCH
# =====================================================
class ChildBranch(models.Model):

    id = models.BigAutoField(primary_key=True)

    branch = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        related_name="child_branches"
    )

    child_number = models.IntegerField()

    grafting_date = models.DateField(null=True, blank=True)

    image = models.ImageField(
        upload_to="child_branches/",
        null=True,
        blank=True
    )

    class Meta:
        ordering = ["child_number"]

    def fruit_count(self):
        return self.fruits.count()

    def __str__(self):
        return f"Child {self.child_number} - Branch {self.branch.branch_number}"


# =====================================================
# FRUIT
# =====================================================
class Fruit(models.Model):

    id = models.BigAutoField(primary_key=True)

    STATUS_CHOICES = [
        ('growing', 'Growing'),
        ('ready', 'Ready for Harvest'),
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

    class Meta:
        unique_together = ("child_branch", "fruit_number")
        ordering = ["fruit_number"]

    def save(self, *args, **kwargs):

        # Auto fruit number
        if not self.fruit_number:
            last = Fruit.objects.filter(
                child_branch=self.child_branch
            ).order_by("-fruit_number").first()

            self.fruit_number = (last.fruit_number + 1) if last else 1

        # Calculate ripening date
        if self.start_date:
            self.ripening_date = self.start_date + timedelta(days=self.ripening_days)

        # Auto status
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
        return f"Fruit {self.fruit_number}"