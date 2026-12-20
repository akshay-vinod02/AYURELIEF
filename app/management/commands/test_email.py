from django.core.management.base import BaseCommand
from django.core.mail import send_mail
from django.conf import settings


class Command(BaseCommand):
    help = 'Test email configuration by sending a test email'

    def handle(self, *args, **options):
        try:
            subject = 'AyuRelief Email Test'
            message = '''
This is a test email from your AyuRelief Django application.

If you receive this email, your email configuration is working correctly!

Email settings:
- Host: smtp.gmail.com
- Port: 587
- TLS: Enabled
- From: abhinavm7666@gmail.com
- To: abhinavm7666@gmail.com

Test completed successfully.
            '''
            
            send_mail(
                subject=subject,
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_EMAIL],
                fail_silently=False,
            )
            
            self.stdout.write(
                self.style.SUCCESS('✅ Test email sent successfully!')
            )
            self.stdout.write(
                f'Email sent from: {settings.DEFAULT_FROM_EMAIL}'
            )
            self.stdout.write(
                f'Email sent to: {settings.CONTACT_EMAIL}'
            )
            
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'❌ Failed to send test email: {e}')
            )
            self.stdout.write(
                'Please check your email configuration in settings.py and .env file'
            )
