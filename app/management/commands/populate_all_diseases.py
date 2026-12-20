from django.core.management.base import BaseCommand
from django.core.management import call_command
from app.models import Ailment, Remedy


class Command(BaseCommand):
    help = 'Populate database with all 100 diseases and their Ayurvedic remedies'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting comprehensive database population...'))
        
        # Get initial counts
        initial_ailments = Ailment.objects.count()
        initial_remedies = Remedy.objects.count()
        
        self.stdout.write(f'Initial counts - Ailments: {initial_ailments}, Remedies: {initial_remedies}')
        
        try:
            # Run all population commands
            self.stdout.write('\n=== Phase 1: Basic diseases ===')
            call_command('populate_diseases')
            
            self.stdout.write('\n=== Phase 2: Additional diseases ===')
            call_command('populate_more_diseases')
            
            self.stdout.write('\n=== Phase 3: Final diseases ===')
            call_command('populate_final_diseases')
            
            # Get final counts
            final_ailments = Ailment.objects.count()
            final_remedies = Remedy.objects.count()
            
            self.stdout.write(f'\nFinal counts - Ailments: {final_ailments}, Remedies: {final_remedies}')
            self.stdout.write(f'Added {final_ailments - initial_ailments} new ailments')
            self.stdout.write(f'Added {final_remedies - initial_remedies} new remedies')
            
            self.stdout.write(self.style.SUCCESS('\n🎉 Database population completed successfully!'))
            self.stdout.write(self.style.SUCCESS('Your Ayurveda application now has comprehensive disease and remedy data.'))
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error during population: {str(e)}'))
            raise e
