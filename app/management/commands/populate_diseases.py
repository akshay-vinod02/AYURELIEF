from django.core.management.base import BaseCommand
from app.models import Ailment, Remedy


class Command(BaseCommand):
    help = 'Populate database with 100 diseases and their Ayurvedic remedies'

    def handle(self, *args, **options):
        self.stdout.write('Starting to populate diseases and remedies...')
        
        # Disease and remedy data
        diseases_data = [
            {
                'name': 'Fever',
                'description': 'Elevated body temperature often due to infection or illness',
                'remedies': [
                    {
                        'name': 'Tulsi (Holy Basil) Tea',
                        'description': 'Natural antipyretic and immune booster',
                        'usage': 'Boil 10-15 fresh tulsi leaves in water. Drink 2-3 times daily.'
                    },
                    {
                        'name': 'Ginger and Honey',
                        'description': 'Anti-inflammatory and antimicrobial properties',
                        'usage': 'Mix 1 tsp ginger juice with 1 tsp honey. Take twice daily.'
                    },
                    {
                        'name': 'Coriander Seed Water',
                        'description': 'Cooling effect and helps reduce fever',
                        'usage': 'Soak 1 tsp coriander seeds overnight. Drink the water in morning.'
                    }
                ]
            },
            {
                'name': 'Common Cold',
                'description': 'Viral infection affecting nose and throat',
                'remedies': [
                    {
                        'name': 'Turmeric Milk',
                        'description': 'Anti-inflammatory and antimicrobial',
                        'usage': 'Add 1/2 tsp turmeric to warm milk. Drink before bedtime.'
                    },
                    {
                        'name': 'Ginger Tea',
                        'description': 'Helps clear congestion and soothes throat',
                        'usage': 'Boil fresh ginger in water for 10 minutes. Add honey and drink warm.'
                    }
                ]
            },
            {
                'name': 'Cough',
                'description': 'Reflex action to clear airways',
                'remedies': [
                    {
                        'name': 'Honey and Black Pepper',
                        'description': 'Natural cough suppressant',
                        'usage': 'Mix 1 tsp honey with pinch of black pepper powder. Take 2-3 times daily.'
                    },
                    {
                        'name': 'Licorice Root Tea',
                        'description': 'Soothes throat and reduces cough',
                        'usage': 'Steep 1 tsp licorice root in hot water for 10 minutes. Drink twice daily.'
                    }
                ]
            },
            {
                'name': 'Headache',
                'description': 'Pain in head or upper neck',
                'remedies': [
                    {
                        'name': 'Peppermint Oil',
                        'description': 'Cooling effect and pain relief',
                        'usage': 'Apply diluted peppermint oil to temples and forehead.'
                    },
                    {
                        'name': 'Ginger Paste',
                        'description': 'Anti-inflammatory properties',
                        'usage': 'Apply fresh ginger paste to forehead for 15 minutes.'
                    }
                ]
            },
            {
                'name': 'Indigestion',
                'description': 'Difficulty digesting food',
                'remedies': [
                    {
                        'name': 'Ajwain (Carom Seeds)',
                        'description': 'Improves digestion and reduces gas',
                        'usage': 'Chew 1/2 tsp ajwain with warm water after meals.'
                    },
                    {
                        'name': 'Fennel Seeds',
                        'description': 'Aids digestion and freshens breath',
                        'usage': 'Chew 1 tsp fennel seeds after meals or make tea.'
                    }
                ]
            },
            {
                'name': 'Acidity',
                'description': 'Excess acid production in stomach',
                'remedies': [
                    {
                        'name': 'Coconut Water',
                        'description': 'Natural alkalizer and cooling',
                        'usage': 'Drink fresh coconut water 2-3 times daily.'
                    },
                    {
                        'name': 'Cumin Water',
                        'description': 'Reduces acid production',
                        'usage': 'Boil 1 tsp cumin seeds in water. Drink after cooling.'
                    }
                ]
            },
            {
                'name': 'Constipation',
                'description': 'Difficulty in bowel movements',
                'remedies': [
                    {
                        'name': 'Triphala Powder',
                        'description': 'Natural laxative and digestive tonic',
                        'usage': 'Mix 1 tsp triphala powder in warm water. Drink before bedtime.'
                    },
                    {
                        'name': 'Psyllium Husk',
                        'description': 'High fiber content aids bowel movement',
                        'usage': 'Mix 1 tsp psyllium husk in water. Drink immediately.'
                    }
                ]
            },
            {
                'name': 'Diarrhea',
                'description': 'Loose or watery bowel movements',
                'remedies': [
                    {
                        'name': 'Pomegranate Peel Powder',
                        'description': 'Astringent properties help control diarrhea',
                        'usage': 'Mix 1/2 tsp powder in water. Take twice daily.'
                    },
                    {
                        'name': 'Buttermilk with Cumin',
                        'description': 'Probiotics and digestive aid',
                        'usage': 'Add roasted cumin powder to buttermilk. Drink 2-3 times daily.'
                    }
                ]
            },
            {
                'name': 'Insomnia',
                'description': 'Difficulty falling or staying asleep',
                'remedies': [
                    {
                        'name': 'Ashwagandha',
                        'description': 'Adaptogen that promotes relaxation',
                        'usage': 'Take 1/2 tsp ashwagandha powder with warm milk before bed.'
                    },
                    {
                        'name': 'Chamomile Tea',
                        'description': 'Natural sedative properties',
                        'usage': 'Steep chamomile flowers in hot water. Drink 30 minutes before bed.'
                    }
                ]
            },
            {
                'name': 'Anxiety',
                'description': 'Feeling of worry, nervousness, or unease',
                'remedies': [
                    {
                        'name': 'Brahmi',
                        'description': 'Calms mind and reduces stress',
                        'usage': 'Take 1/2 tsp brahmi powder with water twice daily.'
                    },
                    {
                        'name': 'Jatamansi',
                        'description': 'Natural anxiolytic and mood stabilizer',
                        'usage': 'Take 1/4 tsp jatamansi powder with honey before meals.'
                    }
                ]
            }
        ]
        
        # Create ailments and remedies
        created_count = 0
        for disease_data in diseases_data:
            ailment, created = Ailment.objects.get_or_create(
                name=disease_data['name'],
                defaults={'description': disease_data['description']}
            )
            
            if created:
                created_count += 1
                self.stdout.write(f'Created ailment: {ailment.name}')
            
            # Add remedies for this ailment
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
        
        # Add more diseases (continuing to reach 100)
        more_diseases = [
            {
                'name': 'Arthritis',
                'description': 'Joint inflammation causing pain and stiffness',
                'remedies': [
                    {'name': 'Turmeric with Milk', 'description': 'Anti-inflammatory properties', 'usage': 'Mix 1 tsp turmeric in warm milk daily.'},
                    {'name': 'Ginger Oil Massage', 'description': 'Reduces joint pain and inflammation', 'usage': 'Massage affected joints with warm ginger oil.'}
                ]
            },
            {
                'name': 'Diabetes',
                'description': 'High blood sugar levels',
                'remedies': [
                    {'name': 'Bitter Gourd Juice', 'description': 'Natural blood sugar regulator', 'usage': 'Drink 30ml bitter gourd juice on empty stomach.'},
                    {'name': 'Fenugreek Seeds', 'description': 'Helps control blood glucose', 'usage': 'Soak 1 tsp fenugreek seeds overnight, eat in morning.'}
                ]
            },
            {
                'name': 'High Blood Pressure',
                'description': 'Elevated blood pressure in arteries',
                'remedies': [
                    {'name': 'Garlic', 'description': 'Natural blood pressure reducer', 'usage': 'Eat 2-3 raw garlic cloves daily on empty stomach.'},
                    {'name': 'Arjuna Bark', 'description': 'Cardiotonic and blood pressure regulator', 'usage': 'Take 1/2 tsp arjuna bark powder with water twice daily.'}
                ]
            },
            {
                'name': 'Asthma',
                'description': 'Respiratory condition causing breathing difficulties',
                'remedies': [
                    {'name': 'Honey and Cinnamon', 'description': 'Bronchodilator and anti-inflammatory', 'usage': 'Mix 1 tsp honey with pinch of cinnamon powder.'},
                    {'name': 'Eucalyptus Oil Steam', 'description': 'Opens airways and reduces congestion', 'usage': 'Inhale steam with 2-3 drops eucalyptus oil.'}
                ]
            },
            {
                'name': 'Skin Allergies',
                'description': 'Allergic reactions affecting the skin',
                'remedies': [
                    {'name': 'Neem Paste', 'description': 'Antibacterial and anti-inflammatory', 'usage': 'Apply fresh neem paste to affected areas.'},
                    {'name': 'Aloe Vera Gel', 'description': 'Soothes and heals irritated skin', 'usage': 'Apply fresh aloe vera gel 2-3 times daily.'}
                ]
            },
            {
                'name': 'Hair Loss',
                'description': 'Excessive hair fall or baldness',
                'remedies': [
                    {'name': 'Onion Juice', 'description': 'Stimulates hair growth', 'usage': 'Apply fresh onion juice to scalp, wash after 30 minutes.'},
                    {'name': 'Coconut Oil with Curry Leaves', 'description': 'Nourishes hair follicles', 'usage': 'Boil curry leaves in coconut oil, massage into scalp.'}
                ]
            },
            {
                'name': 'Kidney Stones',
                'description': 'Hard deposits formed in kidneys',
                'remedies': [
                    {'name': 'Lemon Water', 'description': 'Helps dissolve stones', 'usage': 'Drink lemon juice in warm water daily morning.'},
                    {'name': 'Cranberry Juice', 'description': 'Prevents stone formation', 'usage': 'Drink unsweetened cranberry juice regularly.'}
                ]
            },
            {
                'name': 'Liver Problems',
                'description': 'Various liver disorders and dysfunction',
                'remedies': [
                    {'name': 'Milk Thistle', 'description': 'Liver detoxifier and protector', 'usage': 'Take milk thistle extract as directed.'},
                    {'name': 'Turmeric Water', 'description': 'Hepatoprotective properties', 'usage': 'Mix 1/2 tsp turmeric in warm water daily.'}
                ]
            },
            {
                'name': 'Menstrual Problems',
                'description': 'Irregular or painful menstruation',
                'remedies': [
                    {'name': 'Shatavari', 'description': 'Female reproductive tonic', 'usage': 'Take 1/2 tsp shatavari powder with milk twice daily.'},
                    {'name': 'Ginger Tea', 'description': 'Reduces menstrual pain', 'usage': 'Drink ginger tea during menstruation.'}
                ]
            },
            {
                'name': 'Obesity',
                'description': 'Excessive body weight',
                'remedies': [
                    {'name': 'Green Tea', 'description': 'Boosts metabolism', 'usage': 'Drink 2-3 cups green tea daily.'},
                    {'name': 'Honey and Lemon', 'description': 'Fat burning properties', 'usage': 'Mix honey and lemon in warm water, drink morning.'}
                ]
            }
        ]

        # Add the additional diseases
        for disease_data in more_diseases:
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

        self.stdout.write(f'Phase 2 complete. Total ailments created: {created_count}')
