from django.core.management.base import BaseCommand
from app.models import Ailment, Remedy


class Command(BaseCommand):
    help = 'Populate database with final set of diseases to complete 100 diseases'

    def handle(self, *args, **options):
        self.stdout.write('Adding final set of diseases and remedies...')
        
        # Final set of diseases to complete 100
        diseases_data = [
            {
                'name': 'Chronic Fatigue',
                'description': 'Persistent tiredness and exhaustion',
                'remedies': [
                    {'name': 'Rhodiola', 'description': 'Adaptogen that fights fatigue', 'usage': 'Take rhodiola extract in morning.'},
                    {'name': 'Coenzyme Q10', 'description': 'Boosts cellular energy', 'usage': 'Take CoQ10 supplement with meals.'}
                ]
            },
            {
                'name': 'Fibromyalgia',
                'description': 'Widespread muscle pain and tenderness',
                'remedies': [
                    {'name': 'Magnesium', 'description': 'Relaxes muscles and nerves', 'usage': 'Take magnesium supplement before bed.'},
                    {'name': 'Turmeric', 'description': 'Anti-inflammatory properties', 'usage': 'Take turmeric with black pepper daily.'}
                ]
            },
            {
                'name': 'Gout',
                'description': 'Painful inflammation of joints',
                'remedies': [
                    {'name': 'Cherry Juice', 'description': 'Reduces uric acid levels', 'usage': 'Drink tart cherry juice daily.'},
                    {'name': 'Celery Seed', 'description': 'Natural diuretic', 'usage': 'Take celery seed extract.'}
                ]
            },
            {
                'name': 'Sciatica',
                'description': 'Pain radiating along sciatic nerve',
                'remedies': [
                    {'name': 'Willow Bark', 'description': 'Natural pain reliever', 'usage': 'Take willow bark extract.'},
                    {'name': 'Hot/Cold Therapy', 'description': 'Reduces inflammation', 'usage': 'Alternate hot and cold packs.'}
                ]
            },
            {
                'name': 'Carpal Tunnel',
                'description': 'Nerve compression in wrist',
                'remedies': [
                    {'name': 'Vitamin B6', 'description': 'Supports nerve health', 'usage': 'Take B6 supplement daily.'},
                    {'name': 'Wrist Exercises', 'description': 'Improves flexibility', 'usage': 'Perform gentle wrist stretches.'}
                ]
            },
            {
                'name': 'Tinnitus',
                'description': 'Ringing or buzzing in ears',
                'remedies': [
                    {'name': 'Ginkgo Biloba', 'description': 'Improves blood circulation', 'usage': 'Take ginkgo extract daily.'},
                    {'name': 'Zinc', 'description': 'May reduce tinnitus symptoms', 'usage': 'Take zinc supplement.'}
                ]
            },
            {
                'name': 'Vertigo',
                'description': 'Sensation of spinning or dizziness',
                'remedies': [
                    {'name': 'Ginger', 'description': 'Reduces nausea and dizziness', 'usage': 'Take ginger capsules or tea.'},
                    {'name': 'Canalith Repositioning', 'description': 'Physical therapy technique', 'usage': 'Perform Epley maneuver.'}
                ]
            },
            {
                'name': 'Motion Sickness',
                'description': 'Nausea from movement',
                'remedies': [
                    {'name': 'Ginger Root', 'description': 'Prevents nausea', 'usage': 'Take ginger before traveling.'},
                    {'name': 'Peppermint', 'description': 'Soothes stomach', 'usage': 'Inhale peppermint oil or drink tea.'}
                ]
            },
            {
                'name': 'Bad Breath',
                'description': 'Unpleasant odor from mouth',
                'remedies': [
                    {'name': 'Oil Pulling', 'description': 'Removes bacteria', 'usage': 'Swish coconut oil for 15 minutes.'},
                    {'name': 'Parsley', 'description': 'Natural breath freshener', 'usage': 'Chew fresh parsley leaves.'}
                ]
            },
            {
                'name': 'Tooth Pain',
                'description': 'Pain in or around teeth',
                'remedies': [
                    {'name': 'Clove Oil', 'description': 'Natural anesthetic', 'usage': 'Apply clove oil to affected tooth.'},
                    {'name': 'Salt Water Rinse', 'description': 'Reduces inflammation', 'usage': 'Rinse with warm salt water.'}
                ]
            },
            {
                'name': 'Gingivitis',
                'description': 'Inflammation of gums',
                'remedies': [
                    {'name': 'Tea Tree Oil', 'description': 'Antimicrobial properties', 'usage': 'Add to toothpaste or mouthwash.'},
                    {'name': 'Aloe Vera', 'description': 'Soothes inflamed gums', 'usage': 'Apply aloe gel to gums.'}
                ]
            },
            {
                'name': 'Canker Sores',
                'description': 'Small ulcers in mouth',
                'remedies': [
                    {'name': 'Honey', 'description': 'Antibacterial and healing', 'usage': 'Apply raw honey to sores.'},
                    {'name': 'Coconut Oil', 'description': 'Anti-inflammatory', 'usage': 'Apply coconut oil to affected area.'}
                ]
            },
            {
                'name': 'Dry Eyes',
                'description': 'Insufficient tear production',
                'remedies': [
                    {'name': 'Omega-3 Fatty Acids', 'description': 'Improves tear quality', 'usage': 'Take fish oil supplements.'},
                    {'name': 'Warm Compress', 'description': 'Stimulates tear glands', 'usage': 'Apply warm compress to eyes.'}
                ]
            },
            {
                'name': 'Eye Strain',
                'description': 'Tired, sore eyes from overuse',
                'remedies': [
                    {'name': 'Cucumber Slices', 'description': 'Cooling and soothing', 'usage': 'Place cucumber slices on closed eyes.'},
                    {'name': '20-20-20 Rule', 'description': 'Prevents eye strain', 'usage': 'Look at something 20 feet away for 20 seconds every 20 minutes.'}
                ]
            },
            {
                'name': 'Pink Eye',
                'description': 'Inflammation of eye membrane',
                'remedies': [
                    {'name': 'Chamomile Tea', 'description': 'Anti-inflammatory', 'usage': 'Use cooled chamomile tea as eye wash.'},
                    {'name': 'Cold Compress', 'description': 'Reduces swelling', 'usage': 'Apply cold compress to affected eye.'}
                ]
            },
            {
                'name': 'Stye',
                'description': 'Infected eyelash follicle',
                'remedies': [
                    {'name': 'Warm Compress', 'description': 'Promotes drainage', 'usage': 'Apply warm compress 3-4 times daily.'},
                    {'name': 'Tea Bag Compress', 'description': 'Antibacterial properties', 'usage': 'Use warm green tea bag as compress.'}
                ]
            },
            {
                'name': 'Wrinkles',
                'description': 'Lines and creases in skin',
                'remedies': [
                    {'name': 'Retinol', 'description': 'Promotes cell turnover', 'usage': 'Apply retinol cream at night.'},
                    {'name': 'Vitamin C Serum', 'description': 'Antioxidant protection', 'usage': 'Apply vitamin C serum in morning.'}
                ]
            },
            {
                'name': 'Age Spots',
                'description': 'Dark spots on skin from aging',
                'remedies': [
                    {'name': 'Lemon Juice', 'description': 'Natural bleaching agent', 'usage': 'Apply fresh lemon juice to spots.'},
                    {'name': 'Apple Cider Vinegar', 'description': 'Exfoliates and lightens', 'usage': 'Dilute and apply to age spots.'}
                ]
            },
            {
                'name': 'Stretch Marks',
                'description': 'Streaks on skin from stretching',
                'remedies': [
                    {'name': 'Cocoa Butter', 'description': 'Moisturizes and heals', 'usage': 'Apply cocoa butter twice daily.'},
                    {'name': 'Vitamin E Oil', 'description': 'Promotes skin healing', 'usage': 'Massage vitamin E oil into marks.'}
                ]
            },
            {
                'name': 'Cellulite',
                'description': 'Dimpled appearance of skin',
                'remedies': [
                    {'name': 'Coffee Scrub', 'description': 'Improves circulation', 'usage': 'Massage coffee grounds on affected areas.'},
                    {'name': 'Dry Brushing', 'description': 'Stimulates lymphatic drainage', 'usage': 'Brush skin with dry brush before shower.'}
                ]
            },
            {
                'name': 'Sunburn',
                'description': 'Skin damage from UV radiation',
                'remedies': [
                    {'name': 'Aloe Vera', 'description': 'Cooling and healing', 'usage': 'Apply fresh aloe vera gel to burned skin.'},
                    {'name': 'Cool Milk Compress', 'description': 'Soothes and moisturizes', 'usage': 'Apply cool milk with soft cloth.'}
                ]
            },
            {
                'name': 'Warts',
                'description': 'Viral skin growths',
                'remedies': [
                    {'name': 'Apple Cider Vinegar', 'description': 'Acidic properties fight virus', 'usage': 'Apply diluted ACV with cotton ball.'},
                    {'name': 'Duct Tape', 'description': 'Occlusion therapy', 'usage': 'Cover wart with duct tape for 6 days.'}
                ]
            },
            {
                'name': 'Fungal Infections',
                'description': 'Infections caused by fungi',
                'remedies': [
                    {'name': 'Tea Tree Oil', 'description': 'Antifungal properties', 'usage': 'Apply diluted tea tree oil to affected area.'},
                    {'name': 'Garlic', 'description': 'Natural antifungal', 'usage': 'Apply crushed garlic to infection.'}
                ]
            },
            {
                'name': 'Athletes Foot',
                'description': 'Fungal infection of feet',
                'remedies': [
                    {'name': 'Antifungal Powder', 'description': 'Keeps feet dry', 'usage': 'Apply antifungal powder to feet and shoes.'},
                    {'name': 'Vinegar Soak', 'description': 'Creates acidic environment', 'usage': 'Soak feet in diluted vinegar solution.'}
                ]
            },
            {
                'name': 'Nail Fungus',
                'description': 'Fungal infection of nails',
                'remedies': [
                    {'name': 'Oregano Oil', 'description': 'Powerful antifungal', 'usage': 'Apply diluted oregano oil to affected nail.'},
                    {'name': 'Vicks VapoRub', 'description': 'Antifungal ingredients', 'usage': 'Apply small amount to infected nail.'}
                ]
            },
            {
                'name': 'Dandruff',
                'description': 'Flaky scalp condition',
                'remedies': [
                    {'name': 'Tea Tree Oil Shampoo', 'description': 'Antifungal properties', 'usage': 'Use shampoo with tea tree oil.'},
                    {'name': 'Apple Cider Vinegar Rinse', 'description': 'Balances scalp pH', 'usage': 'Rinse hair with diluted ACV.'}
                ]
            },
            {
                'name': 'Lice',
                'description': 'Parasitic insects in hair',
                'remedies': [
                    {'name': 'Neem Oil', 'description': 'Natural insecticide', 'usage': 'Apply neem oil to hair and scalp.'},
                    {'name': 'Fine-tooth Comb', 'description': 'Physical removal', 'usage': 'Comb through wet hair with fine-tooth comb.'}
                ]
            },
            {
                'name': 'Scabies',
                'description': 'Mite infestation of skin',
                'remedies': [
                    {'name': 'Neem Oil', 'description': 'Antiparasitic properties', 'usage': 'Apply neem oil to affected areas.'},
                    {'name': 'Tea Tree Oil', 'description': 'Kills mites', 'usage': 'Apply diluted tea tree oil to skin.'}
                ]
            },
            {
                'name': 'Bed Bugs',
                'description': 'Parasitic insects that bite',
                'remedies': [
                    {'name': 'Diatomaceous Earth', 'description': 'Natural insecticide', 'usage': 'Sprinkle food-grade DE around bed.'},
                    {'name': 'Lavender Oil', 'description': 'Repels bed bugs', 'usage': 'Spray lavender oil around sleeping area.'}
                ]
            },
            {
                'name': 'Mosquito Bites',
                'description': 'Itchy bumps from mosquito bites',
                'remedies': [
                    {'name': 'Ice Pack', 'description': 'Reduces swelling and itching', 'usage': 'Apply ice pack to bites for 10 minutes.'},
                    {'name': 'Calamine Lotion', 'description': 'Dries out bites', 'usage': 'Apply calamine lotion to affected areas.'}
                ]
            },
            {
                'name': 'Bee Stings',
                'description': 'Painful stings from bees',
                'remedies': [
                    {'name': 'Baking Soda Paste', 'description': 'Neutralizes venom', 'usage': 'Make paste with baking soda and water.'},
                    {'name': 'Honey', 'description': 'Anti-inflammatory', 'usage': 'Apply raw honey to sting site.'}
                ]
            },
            {
                'name': 'Poison Ivy',
                'description': 'Allergic reaction to poison ivy',
                'remedies': [
                    {'name': 'Oatmeal Bath', 'description': 'Soothes irritated skin', 'usage': 'Add colloidal oatmeal to cool bath.'},
                    {'name': 'Jewelweed', 'description': 'Natural remedy for poison ivy', 'usage': 'Apply fresh jewelweed juice to rash.'}
                ]
            },
            {
                'name': 'Cuts and Scrapes',
                'description': 'Minor wounds and abrasions',
                'remedies': [
                    {'name': 'Honey', 'description': 'Antibacterial and healing', 'usage': 'Apply raw honey to clean wound.'},
                    {'name': 'Aloe Vera', 'description': 'Promotes healing', 'usage': 'Apply fresh aloe vera gel to wound.'}
                ]
            },
            {
                'name': 'Burns',
                'description': 'Thermal injury to skin',
                'remedies': [
                    {'name': 'Cool Water', 'description': 'Stops burning process', 'usage': 'Run cool water over burn for 10-15 minutes.'},
                    {'name': 'Aloe Vera', 'description': 'Cooling and healing', 'usage': 'Apply fresh aloe vera gel to burn.'}
                ]
            },
            {
                'name': 'Bruises',
                'description': 'Discoloration from injury',
                'remedies': [
                    {'name': 'Arnica', 'description': 'Reduces bruising', 'usage': 'Apply arnica gel to bruised area.'},
                    {'name': 'Ice Pack', 'description': 'Reduces swelling', 'usage': 'Apply ice pack immediately after injury.'}
                ]
            },
            {
                'name': 'Sprains',
                'description': 'Stretched or torn ligaments',
                'remedies': [
                    {'name': 'RICE Protocol', 'description': 'Rest, Ice, Compression, Elevation', 'usage': 'Follow RICE protocol for first 48 hours.'},
                    {'name': 'Turmeric', 'description': 'Anti-inflammatory', 'usage': 'Take turmeric supplement or apply paste.'}
                ]
            },
            {
                'name': 'Muscle Cramps',
                'description': 'Sudden muscle contractions',
                'remedies': [
                    {'name': 'Magnesium', 'description': 'Relaxes muscles', 'usage': 'Take magnesium supplement or apply oil.'},
                    {'name': 'Pickle Juice', 'description': 'Electrolyte replacement', 'usage': 'Drink small amount of pickle juice.'}
                ]
            },
            {
                'name': 'Hiccups',
                'description': 'Involuntary diaphragm spasms',
                'remedies': [
                    {'name': 'Hold Breath', 'description': 'Resets diaphragm', 'usage': 'Hold breath for 10-20 seconds.'},
                    {'name': 'Sugar', 'description': 'Stimulates vagus nerve', 'usage': 'Swallow 1 tsp granulated sugar.'}
                ]
            },
            {
                'name': 'Nosebleeds',
                'description': 'Bleeding from nasal passages',
                'remedies': [
                    {'name': 'Pinch and Lean', 'description': 'Stops bleeding', 'usage': 'Pinch nose and lean forward for 10 minutes.'},
                    {'name': 'Cold Compress', 'description': 'Constricts blood vessels', 'usage': 'Apply cold compress to nose bridge.'}
                ]
            },
            {
                'name': 'Snoring',
                'description': 'Noisy breathing during sleep',
                'remedies': [
                    {'name': 'Sleep Position', 'description': 'Reduces airway obstruction', 'usage': 'Sleep on side instead of back.'},
                    {'name': 'Nasal Strips', 'description': 'Opens nasal passages', 'usage': 'Apply nasal strips before sleep.'}
                ]
            },
            {
                'name': 'Jet Lag',
                'description': 'Sleep disruption from travel',
                'remedies': [
                    {'name': 'Melatonin', 'description': 'Regulates sleep cycle', 'usage': 'Take melatonin at destination bedtime.'},
                    {'name': 'Light Exposure', 'description': 'Resets circadian rhythm', 'usage': 'Get sunlight at destination morning.'}
                ]
            },
            {
                'name': 'Hangover',
                'description': 'Symptoms after alcohol consumption',
                'remedies': [
                    {'name': 'Hydration', 'description': 'Replaces lost fluids', 'usage': 'Drink plenty of water and electrolytes.'},
                    {'name': 'Ginger Tea', 'description': 'Reduces nausea', 'usage': 'Drink ginger tea to settle stomach.'}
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
        
        self.stdout.write(f'Added {created_count} final ailments with remedies.')
        self.stdout.write('Database population complete!')
