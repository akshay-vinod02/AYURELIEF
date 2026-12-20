from django.core.management.base import BaseCommand
from app.models import DoshaTest, User

class Command(BaseCommand):
    help = 'Displays all existing DoshaTest records'

    def handle(self, *args, **kwargs):
        tests = DoshaTest.objects.all()
        if tests.exists():
            self.stdout.write(self.style.SUCCESS('Found the following DoshaTest records:'))
            for test in tests:
                self.stdout.write(
                    f"- User: {test.user.username}, Result: {test.result}, Vata: {test.vata_score}, Pitta: {test.pitta_score}, Kapha: {test.kapha_score}"
                )
        else:
            self.stdout.write(self.style.WARNING('No DoshaTest records found in the database.'))
