from django.core.management.base import BaseCommand
from app.models import Ailment, Remedy


class Command(BaseCommand):
    help = 'Populate database with additional diseases and their Ayurvedic remedies'

    def handle(self, *args, **options):
        self.stdout.write('Adding more diseases and remedies...')
        
        # Additional diseases to reach 100 total
        diseases_data = [
            {
                'name': 'Migraine',
                'description': 'Severe recurring headaches',
                'remedies': [
                    {'name': 'Lavender Oil', 'description': 'Calming and pain-relieving', 'usage': 'Apply diluted lavender oil to temples.'},
                    {'name': 'Butterbur Extract', 'description': 'Reduces migraine frequency', 'usage': 'Take as directed by practitioner.'}
                ]
            },
            {
                'name': 'Depression',
                'description': 'Persistent feeling of sadness',
                'remedies': [
                    {'name': 'St. Johns Wort', 'description': 'Natural mood elevator', 'usage': 'Take as herbal supplement.'},
                    {'name': 'Saffron', 'description': 'Mood enhancer', 'usage': 'Add pinch of saffron to warm milk.'}
                ]
            },
            {
                'name': 'Eczema',
                'description': 'Inflammatory skin condition',
                'remedies': [
                    {'name': 'Coconut Oil', 'description': 'Moisturizes and heals skin', 'usage': 'Apply virgin coconut oil to affected areas.'},
                    {'name': 'Oatmeal Bath', 'description': 'Soothes irritated skin', 'usage': 'Add colloidal oatmeal to bath water.'}
                ]
            },
            {
                'name': 'Psoriasis',
                'description': 'Autoimmune skin condition',
                'remedies': [
                    {'name': 'Turmeric Paste', 'description': 'Anti-inflammatory properties', 'usage': 'Apply turmeric paste to affected areas.'},
                    {'name': 'Dead Sea Salt Bath', 'description': 'Reduces scaling and itching', 'usage': 'Soak in Dead Sea salt bath for 15 minutes.'}
                ]
            },
            {
                'name': 'Sinusitis',
                'description': 'Inflammation of sinus cavities',
                'remedies': [
                    {'name': 'Saline Nasal Rinse', 'description': 'Clears nasal passages', 'usage': 'Use neti pot with saline solution twice daily.'},
                    {'name': 'Steam Inhalation', 'description': 'Opens blocked sinuses', 'usage': 'Inhale steam with eucalyptus oil.'}
                ]
            },
            {
                'name': 'Bronchitis',
                'description': 'Inflammation of bronchial tubes',
                'remedies': [
                    {'name': 'Thyme Tea', 'description': 'Expectorant and antimicrobial', 'usage': 'Steep thyme leaves in hot water, drink warm.'},
                    {'name': 'Honey and Ginger', 'description': 'Soothes throat and reduces cough', 'usage': 'Mix honey with fresh ginger juice.'}
                ]
            },
            {
                'name': 'Gastritis',
                'description': 'Inflammation of stomach lining',
                'remedies': [
                    {'name': 'Chamomile Tea', 'description': 'Anti-inflammatory and soothing', 'usage': 'Drink chamomile tea between meals.'},
                    {'name': 'Licorice Root', 'description': 'Protects stomach lining', 'usage': 'Take licorice root extract as directed.'}
                ]
            },
            {
                'name': 'Ulcers',
                'description': 'Open sores in stomach or intestines',
                'remedies': [
                    {'name': 'Cabbage Juice', 'description': 'Heals ulcers naturally', 'usage': 'Drink fresh cabbage juice on empty stomach.'},
                    {'name': 'Manuka Honey', 'description': 'Antibacterial and healing', 'usage': 'Take 1 tsp manuka honey before meals.'}
                ]
            },
            {
                'name': 'Gallstones',
                'description': 'Hard deposits in gallbladder',
                'remedies': [
                    {'name': 'Apple Cider Vinegar', 'description': 'May help dissolve stones', 'usage': 'Mix 2 tsp in water, drink before meals.'},
                    {'name': 'Milk Thistle', 'description': 'Supports gallbladder function', 'usage': 'Take milk thistle supplement.'}
                ]
            },
            {
                'name': 'Thyroid Problems',
                'description': 'Thyroid gland dysfunction',
                'remedies': [
                    {'name': 'Seaweed', 'description': 'Rich in iodine', 'usage': 'Include seaweed in diet regularly.'},
                    {'name': 'Ashwagandha', 'description': 'Balances thyroid hormones', 'usage': 'Take ashwagandha supplement as directed.'}
                ]
            },
            {
                'name': 'Anemia',
                'description': 'Low red blood cell count',
                'remedies': [
                    {'name': 'Iron-rich Foods', 'description': 'Increases iron levels', 'usage': 'Eat spinach, dates, and pomegranate.'},
                    {'name': 'Nettle Tea', 'description': 'Rich in iron and vitamins', 'usage': 'Drink nettle tea twice daily.'}
                ]
            },
            {
                'name': 'Osteoporosis',
                'description': 'Weak and brittle bones',
                'remedies': [
                    {'name': 'Sesame Seeds', 'description': 'High in calcium', 'usage': 'Eat 1 tbsp sesame seeds daily.'},
                    {'name': 'Horsetail Tea', 'description': 'Rich in silica for bone health', 'usage': 'Drink horsetail tea regularly.'}
                ]
            },
            {
                'name': 'Varicose Veins',
                'description': 'Enlarged, twisted veins',
                'remedies': [
                    {'name': 'Horse Chestnut', 'description': 'Improves circulation', 'usage': 'Take horse chestnut extract.'},
                    {'name': 'Witch Hazel', 'description': 'Reduces inflammation', 'usage': 'Apply witch hazel topically.'}
                ]
            },
            {
                'name': 'Hemorrhoids',
                'description': 'Swollen veins in rectum',
                'remedies': [
                    {'name': 'Aloe Vera', 'description': 'Soothes and reduces inflammation', 'usage': 'Apply aloe vera gel externally.'},
                    {'name': 'Sitz Bath', 'description': 'Reduces pain and swelling', 'usage': 'Sit in warm water for 15 minutes.'}
                ]
            },
            {
                'name': 'UTI (Urinary Tract Infection)',
                'description': 'Infection in urinary system',
                'remedies': [
                    {'name': 'Cranberry Juice', 'description': 'Prevents bacterial adhesion', 'usage': 'Drink unsweetened cranberry juice.'},
                    {'name': 'D-Mannose', 'description': 'Flushes out bacteria', 'usage': 'Take D-mannose supplement.'}
                ]
            },
            {
                'name': 'Prostate Problems',
                'description': 'Enlarged or inflamed prostate',
                'remedies': [
                    {'name': 'Saw Palmetto', 'description': 'Reduces prostate enlargement', 'usage': 'Take saw palmetto extract.'},
                    {'name': 'Pumpkin Seeds', 'description': 'Rich in zinc for prostate health', 'usage': 'Eat handful of pumpkin seeds daily.'}
                ]
            },
            {
                'name': 'Erectile Dysfunction',
                'description': 'Inability to maintain erection',
                'remedies': [
                    {'name': 'Ginseng', 'description': 'Improves blood flow', 'usage': 'Take ginseng supplement.'},
                    {'name': 'Watermelon', 'description': 'Contains citrulline', 'usage': 'Include watermelon in diet.'}
                ]
            },
            {
                'name': 'Infertility',
                'description': 'Difficulty conceiving',
                'remedies': [
                    {'name': 'Maca Root', 'description': 'Balances hormones', 'usage': 'Take maca root powder daily.'},
                    {'name': 'Folic Acid', 'description': 'Essential for fertility', 'usage': 'Take folic acid supplement.'}
                ]
            },
            {
                'name': 'Menopause Symptoms',
                'description': 'Hormonal changes in women',
                'remedies': [
                    {'name': 'Black Cohosh', 'description': 'Reduces hot flashes', 'usage': 'Take black cohosh extract.'},
                    {'name': 'Red Clover', 'description': 'Phytoestrogens help balance hormones', 'usage': 'Drink red clover tea.'}
                ]
            },
            {
                'name': 'PCOS',
                'description': 'Polycystic ovary syndrome',
                'remedies': [
                    {'name': 'Spearmint Tea', 'description': 'Reduces androgen levels', 'usage': 'Drink spearmint tea twice daily.'},
                    {'name': 'Cinnamon', 'description': 'Improves insulin sensitivity', 'usage': 'Add cinnamon to meals.'}
                ]
            }
        ]
        
        created_count = 0
        for disease_data in diseases_data:
            ailment, created = Ailment.objects.get_or_create(
                name=disease_data['name'],
                defaults={'description': disease_data['description']}
            )
            
            if created:
                created_count += 1
                self.stdout.write(f'Created ailment: {ailment.name}')
            
            for remedy_data in disease_data['remedies']:
                remedy, created = Remedy.objects.get_or_create(
                    name=remedy_data['name'],
                    ailment=ailment,
                    defaults={
                        'description': remedy_data['description'],
                        'usage': remedy_data['usage']
                    }
                )
                
                if created:
                    self.stdout.write(f'  Added remedy: {remedy.name}')
        
        self.stdout.write(f'Added {created_count} more ailments with remedies.')
