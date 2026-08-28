import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User

# Create superuser admin
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print("Superuser created: admin / admin123")

# Create test user 1
if not User.objects.filter(username='user1').exists():
    User.objects.create_user('user1', 'user1@example.com', 'user123')
    print("User created: user1 / user123")

# Create test user 2
if not User.objects.filter(username='user2').exists():
    User.objects.create_user('user2', 'user2@example.com', 'user234')
    print("User created: user2 / user234")
