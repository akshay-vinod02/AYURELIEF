from django.contrib.auth.signals import user_logged_in
from django.dispatch import receiver
from .models import UserActivityLog

@receiver(user_logged_in)
def log_user_login(sender, request, user, **kwargs):
    """Log user login events."""
    UserActivityLog.objects.create(user=user, activity_type='login')
