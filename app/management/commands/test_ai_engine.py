"""
Management command to test the AI Remedy Engine
"""

from django.core.management.base import BaseCommand
from app.ai_remedy_engine import ai_engine


class Command(BaseCommand):
    help = 'Test the AI Remedy Engine with various queries'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('🤖 Testing AI Remedy Engine'))
        self.stdout.write('=' * 60)
        
        # Test queries with different types of inputs
        test_queries = [
            # Exact matches
            "fever",
            "diabetes",
            "headache",
            
            # Synonyms
            "stomach pain",
            "breathing problems", 
            "high blood pressure",
            "sleep problems",
            
            # Typos and variations
            "diabetis",
            "fver",
            "stomache ache",
            
            # Symptom-based
            "joint stiffness",
            "skin rash",
            "mental stress",
            "digestive issues",
            
            # Medical terms
            "hypertension",
            "gastritis",
            "insomnia",
            
            # Common phrases
            "I have a cold",
            "back pain",
            "can't sleep",
            "stomach upset"
        ]
        
        for query in test_queries:
            self.stdout.write(f"\n🔍 Testing: '{query}'")
            self.stdout.write("-" * 40)
            
            ailments, confidence, suggestion_type = ai_engine.get_ai_suggestions(query)
            
            if ailments:
                self.stdout.write(
                    f"✅ Found {len(ailments)} suggestions"
                )
                self.stdout.write(
                    f"🎯 Confidence: {confidence.upper()}"
                )
                self.stdout.write(
                    f"🔧 Method: {suggestion_type}"
                )
                
                for i, ailment in enumerate(ailments[:3], 1):  # Show top 3
                    remedy_count = ailment.remedies.count()
                    self.stdout.write(
                        f"   {i}. {ailment.name} ({remedy_count} remedies)"
                    )
            else:
                self.stdout.write("❌ No suggestions found")
                
                # Test general suggestions
                general = ai_engine.get_general_suggestions()
                if general:
                    self.stdout.write("💡 General suggestions available:")
                    for suggestion in general[:3]:
                        self.stdout.write(f"   • {suggestion.name}")
        
        self.stdout.write(f"\n" + "=" * 60)
        self.stdout.write(self.style.SUCCESS('🎉 AI Engine testing completed!'))
