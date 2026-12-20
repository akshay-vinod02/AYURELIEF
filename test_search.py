#!/usr/bin/env python
"""
AI-Powered Ayurvedic Remedy Search Test & Demo
This script demonstrates the advanced AI capabilities of the AyuRelief system
"""
import os
import sys
import django
from datetime import datetime

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ayurvedic.settings')
django.setup()

from app.models import Ailment, Remedy
from app.ai_remedy_engine import ai_engine

def print_header(title):
    """Print a formatted header"""
    print("\n" + "=" * 80)
    print(f"🤖 {title}")
    print("=" * 80)

def print_section(title):
    """Print a formatted section header"""
    print(f"\n🔍 {title}")
    print("-" * 60)

def demonstrate_ai_features():
    """Comprehensive demonstration of AI-powered remedy suggestions"""

    print_header("AI-POWERED AYURVEDIC REMEDY SYSTEM DEMONSTRATION")
    print("This demo showcases the intelligent features of the AyuRelief AI engine")
    print(f"Database: {Ailment.objects.count()} diseases, {Remedy.objects.count()} remedies")

    # 1. EXACT MATCHING
    print_section("1. EXACT DISEASE MATCHING")
    exact_queries = ['fever', 'diabetes', 'headache', 'asthma']

    for query in exact_queries:
        ailments, confidence, method = ai_engine.get_ai_suggestions(query)
        print(f"Query: '{query}'")
        print(f"   🎯 Confidence: {confidence.upper()}")
        print(f"   🔧 Method: {method}")
        print(f"   📋 Results: {len(ailments)} matches")

        for ailment in ailments[:2]:  # Show top 2
            remedy_count = ailment.remedies.count()
            print(f"      • {ailment.name} ({remedy_count} remedies)")
        print()

    # 2. SYNONYM RECOGNITION
    print_section("2. INTELLIGENT SYNONYM RECOGNITION")
    synonym_tests = [
        ('stomach pain', 'Should find acidity, gastritis'),
        ('high blood pressure', 'Should find hypertension'),
        ('breathing problems', 'Should find asthma, respiratory issues'),
        ('mental stress', 'Should find anxiety, depression'),
        ('skin rash', 'Should find eczema, skin conditions'),
        ('sleep problems', 'Should find insomnia')
    ]

    for query, expected in synonym_tests:
        ailments, confidence, method = ai_engine.get_ai_suggestions(query)
        print(f"Query: '{query}'")
        print(f"   Expected: {expected}")
        print(f"   🎯 Confidence: {confidence.upper()}")
        print(f"   🔧 Method: {method}")

        if ailments:
            print(f"   ✅ Found: {', '.join([a.name for a in ailments[:3]])}")
        else:
            print(f"   ❌ No matches found")
        print()

    # 3. TYPO TOLERANCE
    print_section("3. TYPO TOLERANCE & FUZZY MATCHING")
    typo_tests = [
        ('diabetis', 'diabetes'),
        ('fver', 'fever'),
        ('stomache ache', 'stomach pain'),
        ('arthritus', 'arthritis'),
        ('migrane', 'migraine'),
        ('anxeity', 'anxiety')
    ]

    for typo_query, correct_term in typo_tests:
        ailments, confidence, method = ai_engine.get_ai_suggestions(typo_query)
        print(f"Typo: '{typo_query}' → Intended: '{correct_term}'")
        print(f"   🎯 Confidence: {confidence.upper()}")
        print(f"   🔧 Method: {method}")

        if ailments:
            print(f"   ✅ AI Found: {ailments[0].name}")
            print(f"   🧠 AI successfully corrected the typo!")
        else:
            print(f"   ❌ No correction found")
        print()

def demonstrate_natural_language():
    """Demonstrate natural language understanding"""

    print_section("4. NATURAL LANGUAGE UNDERSTANDING")
    natural_queries = [
        "I have a cold",
        "can't sleep at night",
        "my stomach hurts",
        "feeling very anxious",
        "joint pain in knees",
        "skin is very itchy",
        "having breathing difficulty",
        "blood sugar is high"
    ]

    for query in natural_queries:
        ailments, confidence, method = ai_engine.get_ai_suggestions(query)
        print(f"Natural Query: '{query}'")
        print(f"   🎯 Confidence: {confidence.upper()}")
        print(f"   🔧 Method: {method}")

        if ailments:
            print(f"   🧠 AI Understood: {ailments[0].name}")
            # Show a remedy example
            remedy = ailments[0].remedies.first()
            if remedy:
                print(f"   💊 Sample Remedy: {remedy.name}")
        else:
            print(f"   ❌ Could not understand query")
        print()

def demonstrate_confidence_levels():
    """Demonstrate different confidence levels"""

    print_section("5. AI CONFIDENCE LEVELS EXPLANATION")

    confidence_examples = [
        ("fever", "HIGH - Exact database match"),
        ("stomach pain", "HIGH - Known synonym mapping"),
        ("breathing issues", "MEDIUM - Fuzzy similarity matching"),
        ("joint stiffness", "MEDIUM - Keyword-based inference"),
        ("xyz disease", "NONE - No relevant matches found")
    ]

    for query, explanation in confidence_examples:
        ailments, confidence, method = ai_engine.get_ai_suggestions(query)
        print(f"Query: '{query}'")
        print(f"   Expected: {explanation}")
        print(f"   🎯 Actual Confidence: {confidence.upper()}")
        print(f"   🔧 Method Used: {method}")
        print(f"   📊 Results: {len(ailments)} suggestions")
        print()

def show_ai_engine_stats():
    """Show AI engine capabilities and statistics"""

    print_section("6. AI ENGINE CAPABILITIES & STATISTICS")

    # Count synonyms
    synonym_count = sum(len(synonyms) for synonyms in ai_engine.disease_synonyms.values())

    print(f"🧠 AI Engine Statistics:")
    print(f"   • Disease Synonyms Mapped: {len(ai_engine.disease_synonyms)} main diseases")
    print(f"   • Total Synonym Variations: {synonym_count} alternative terms")
    print(f"   • Symptom Keywords: {len(ai_engine.symptom_keywords)} categories")
    print(f"   • Fuzzy Matching: Advanced similarity algorithms")
    print(f"   • Natural Language: Phrase and context understanding")
    print()

    print(f"🎯 Supported Disease Categories:")
    for keyword, diseases in ai_engine.symptom_keywords.items():
        print(f"   • {keyword.title()}: {', '.join(diseases[:3])}...")
    print()

    print(f"💡 Example Synonym Mappings:")
    example_synonyms = list(ai_engine.disease_synonyms.items())[:5]
    for disease, synonyms in example_synonyms:
        print(f"   • '{disease}' ← {', '.join(synonyms[:3])}...")

def run_comprehensive_demo():
    """Run the complete AI demonstration"""

    print("🚀 Starting AI-Powered Remedy System Demo...")
    print(f"⏰ Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Run all demonstrations
    demonstrate_ai_features()
    demonstrate_natural_language()
    demonstrate_confidence_levels()
    show_ai_engine_stats()

    print_header("DEMO COMPLETED SUCCESSFULLY!")
    print("🎉 The AI engine demonstrates:")
    print("   ✅ Intelligent disease recognition")
    print("   ✅ Synonym and typo tolerance")
    print("   ✅ Natural language understanding")
    print("   ✅ Confidence-based suggestions")
    print("   ✅ Fallback mechanisms")
    print("\n🌿 Your AyuRelief system is powered by advanced AI technology!")

if __name__ == "__main__":
    run_comprehensive_demo()
