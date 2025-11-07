
from django.apps import AppConfig
from django.db.models.signals import post_migrate

class ApiConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'api'

    def ready(self):
        from .signals import ensure_test_user  # noqa
        post_migrate.connect(ensure_test_user, sender=self)
