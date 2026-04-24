from django.utils import timezone
from .models import Fruit

def harvest_alert():
    today = timezone.now().date()

    fruits_ready = Fruit.objects.filter(
        ripening_date__lte=today
    ).exclude(harvest_status='harvested')

    return fruits_ready