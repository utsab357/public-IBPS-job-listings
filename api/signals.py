
from django.contrib.auth import get_user_model

def ensure_test_user(**kwargs):
    User = get_user_model()
    username = 'testuser'
    password = 'testpass123'
    if not User.objects.filter(username=username).exists():
        user = User.objects.create_user(username=username, password=password, email='test@example.com')
        user.is_staff = True
        user.save()
