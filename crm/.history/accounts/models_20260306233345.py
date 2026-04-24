from django.db import models


class Zone(models.Model):
    zone_name = models.CharField(max_length=100)

    def __str__(self):
        return self.zone_name


class Tree(models.Model):
    zone = models.ForeignKey(Zone, on_delete=models.CASCADE, related_name="trees")
    tree_number = models.IntegerField()
    planted_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Tree {self.tree_number} - {self.zone.zone_name}"


class Branch(models.Model):
    tree = models.ForeignKey(Tree, on_delete=models.CASCADE, related_name="branches")
    branch_number = models.IntegerField()

    def __str__(self):
        return f"Branch {self.branch_number} - Tree {self.tree.tree_number}"


class Fruit(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name="fruits")
    fruit_number = models.IntegerField()
    ripening_date = models.DateField()
    
    STATUS_CHOICES = [
        ('not_ready', 'Not Ready'),
        ('ready', 'Ready for Harvest'),
        ('harvested', 'Harvested')
    ]

    harvest_status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='not_ready'
    )

    def __str__(self):
        return f"Fruit {self.fruit_number} - Branch {self.branch.branch_number}"