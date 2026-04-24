from django.db import models
from django.utils import timezone


class ZoneCategory(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Zone Category"
        verbose_name_plural = "Zone Categories"

    def __str__(self):
        return self.name


class Zone(models.Model):
    category = models.ForeignKey(
        ZoneCategory,
        on_delete=models.CASCADE,
        related_name="zones"
    )
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Zone"
        verbose_name_plural = "Zones"

    def __str__(self):
        return f"{self.name} ({self.category.name})"


class TreeCategory(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Tree Category"
        verbose_name_plural = "Tree Categories"

    def __str__(self):
        return self.name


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

    class Meta:
        verbose_name = "Tree"
        verbose_name_plural = "Trees"
        ordering = ["tree_number"]

    def __str__(self):
        return f"Tree {self.tree_number} - {self.zone.name}"


class Branch(models.Model):
    tree = models.ForeignKey(
        Tree,
        on_delete=models.CASCADE,
        related_name="branches"
    )

    branch_number = models.IntegerField()

    class Meta:
        verbose_name = "Branch"
        verbose_name_plural = "Branches"
        ordering = ["branch_number"]

    def __str__(self):
        return f"Branch {self.branch_number} - Tree {self.tree.tree_number}"


class Fruit(models.Model):
    STATUS_CHOICES = [
        ('not_ready', 'Not Ready'),
        ('ready', 'Ready for Harvest'),
        ('harvested', 'Harvested'),
    ]

    branch = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        related_name="fruits"
    )

    fruit_number = models.IntegerField()
    ripening_date = models.DateField()

    harvest_status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='not_ready'
    )

    class Meta:
        verbose_name = "Fruit"
        verbose_name_plural = "Fruits"
        ordering = ["ripening_date"]

    def is_ready_for_harvest(self):
        return self.ripening_date <= timezone.now().date() and self.harvest_status != "harvested"

    def __str__(self):
        return f"Fruit {self.fruit_number} - Branch {self.branch.branch_number}"