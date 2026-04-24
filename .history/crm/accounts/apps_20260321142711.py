from django.apps import AppConfig
from dja

class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'

    def ready(self):
        import accounts.models   # ✅ LOAD SIGNAL
