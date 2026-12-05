from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils.crypto import get_random_string
import os

User = get_user_model()

class Command(BaseCommand):
    def handle(self, *args, **options):
        username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin')
        email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@example.com')
        
        # چک می‌کند که آیا کاربر از قبل وجود دارد یا نه
        if not User.objects.filter(username=username).exists():
            print(f"Creating superuser: {username}")
            password = get_random_string(10) # یک پسورد تصادفی می‌سازد
            User.objects.create_superuser(username, email, password)
            print(f"Superuser '{username}' created successfully with password: {password}")
        else:
            print(f"Superuser '{username}' already exists. Skipping creation.")