"""
Django management command to load comprehensive Ayurvedic disease and remedy data
Usage: python manage.py load_comprehensive_data
"""

from django.core.management.base import BaseCommand
from django.db import transaction
from remedies.models import Ailment, Remedy
import sys
import os

# Add the data directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', '..', 'data'))

try:
    from comprehensive_ayurvedic_data import COMPREHENSIVE_AYURVEDIC_DATA
except ImportError:
    print("Error: Could not import comprehensive_ayurvedic_data.py")
    print("Make sure the file exists in the data/ directory")
    sys.exit(1)


class Command(BaseCommand):
    help = 'Load comprehensive Ayurvedic disease and remedy data into the database'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing data before loading new data',
        )
        parser.add_argument(    
            '--dry-run',
            action='store_true',
            help='Show what would be loaded without actually loading it',
        )

    def handle(self, *args, **options):
        if options['dry_run']:
            self.stdout.write(
                self.style.WARNING('DRY RUN MODE - No data will be saved to database')
            )
            self.show_data_summary()
            return

        if options['clear']:
            self.stdout.write('Clearing existing data...')
            with transaction.atomic():
                Remedy.objects.all().delete()
                Ailment.objects.all().delete()
            self.stdout.write(
                self.style.SUCCESS('Successfully cleared existing data')
            )

        self.stdout.write('Loading comprehensive Ayurvedic data...')
        
        try:
            with transaction.atomic():
                self.load_data()
            
            self.stdout.write(
                self.style.SUCCESS(
                    f'Successfully loaded {len(COMPREHENSIVE_AYURVEDIC_DATA)} ailments '
                    f'with their remedies into the database'
                )
            )
            
            # Show summary
            total_ailments = Ailment.objects.count()
            total_remedies = Remedy.objects.count()
            self.stdout.write(
                self.style.SUCCESS(
                    f'Database now contains: {total_ailments} ailments and {total_remedies} remedies'
                )
            )
            
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Error loading data: {str(e)}')
            )
            raise

    def show_data_summary(self):
        """Show summary of data that would be loaded"""
        self.stdout.write('\n=== DATA SUMMARY ===')
        
        total_remedies = 0
        for ailment_name, ailment_data in COMPREHENSIVE_AYURVEDIC_DATA.items():
            remedy_count = len(ailment_data['remedies'])
            total_remedies += remedy_count
            self.stdout.write(f'• {ailment_name}: {remedy_count} remedies')
        
        self.stdout.write(f'\nTotal: {len(COMPREHENSIVE_AYURVEDIC_DATA)} ailments, {total_remedies} remedies')

    def load_data(self):
        """Load all ailments and remedies into the database"""
        
        for ailment_name, ailment_data in COMPREHENSIVE_AYURVEDIC_DATA.items():
            self.stdout.write(f'Loading {ailment_name}...')
            
            # Create or get the ailment
            ailment, created = Ailment.objects.get_or_create(
                name=ailment_name,
                defaults={'description': ailment_data['description']}
            )
            
            if not created:
                # Update description if ailment already exists
                ailment.description = ailment_data['description']
                ailment.save()
            
            # Load remedies for this ailment
            for remedy_data in ailment_data['remedies']:
                remedy, created = Remedy.objects.get_or_create(
                    name=remedy_data['name'],
                    ailment=ailment,
                    defaults={
                        'description': remedy_data['description'],
                        'usage': f"Preparation: {remedy_data['preparation']}\n"
                                f"Dosage: {remedy_data['dosage']}\n"
                                f"Precautions: {remedy_data['precautions']}"
                    }
                )
                
                if not created:
                    # Update remedy if it already exists
                    remedy.description = remedy_data['description']
                    remedy.usage = (f"Preparation: {remedy_data['preparation']}\n"
                                   f"Dosage: {remedy_data['dosage']}\n"
                                   f"Precautions: {remedy_data['precautions']}")
                    remedy.save()
            
            self.stdout.write(
                self.style.SUCCESS(
                    f'  ✓ Loaded {len(ailment_data["remedies"])} remedies for {ailment_name}'
                )
            )

    def handle_error(self, error_message):
        """Handle and display errors"""
        self.stdout.write(
            self.style.ERROR(f'Error: {error_message}')
        )
