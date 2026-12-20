#!/usr/bin/env python
"""
AI Code Showcase - Key Functions Demonstration
This file shows the core AI functions and how they work
"""

import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ayurvedic.settings')
django.setup()

from app.ai_remedy_engine import ai_engine
from app.models import Ailment

def showcase_core_ai_functions():
    """Demonstrate the core AI functions with code examples"""
    
    print("🤖 AI REMEDY ENGINE - CORE FUNCTIONS SHOWCASE")
    print("=" * 60)
    
    # 1. MAIN AI SUGGESTION FUNCTION
    print("\n1️⃣ MAIN AI FUNCTION: get_ai_suggestions()")
    print("-" * 40)
    
    query = "stomach pain"
    ailments, confidence, method = ai_engine.get_ai_suggestions(query)
    
    print(f"Code: ai_engine.get_ai_suggestions('{query}')")
    print(f"Returns: ({len(ailments)} ailments, '{confidence}', '{method}')")
    print(f"Result: {[a.name for a in ailments]}")
    
    # 2. EXACT MATCHING
    print("\n2️⃣ EXACT MATCHING: find_exact_matches()")
    print("-" * 40)
    
    exact_matches = ai_engine.find_exact_matches("fever")
    print(f"Code: ai_engine.find_exact_matches('fever')")
    print(f"Returns: {[a.name for a in exact_matches]}")
    
    # 3. SYNONYM MATCHING
    print("\n3️⃣ SYNONYM MATCHING: find_synonym_matches()")
    print("-" * 40)
    
    synonym_matches = ai_engine.find_synonym_matches("mental stress")
    print(f"Code: ai_engine.find_synonym_matches('mental stress')")
    print(f"Returns: {[a.name for a in synonym_matches]}")
    
    # 4. FUZZY MATCHING
    print("\n4️⃣ FUZZY MATCHING: find_fuzzy_matches()")
    print("-" * 40)
    
    fuzzy_matches = ai_engine.find_fuzzy_matches("diabetis", threshold=0.6)
    print(f"Code: ai_engine.find_fuzzy_matches('diabetis', threshold=0.6)")
    print(f"Returns: {[a.name for a in fuzzy_matches[:3]]}")
    
    # 5. SIMILARITY CALCULATION
    print("\n5️⃣ SIMILARITY CALCULATION: calculate_similarity()")
    print("-" * 40)
    
    similarity = ai_engine.calculate_similarity("diabetis", "diabetes")
    print(f"Code: ai_engine.calculate_similarity('diabetis', 'diabetes')")
    print(f"Returns: {similarity:.3f} (similarity score)")
    
    # 6. QUERY NORMALIZATION
    print("\n6️⃣ QUERY NORMALIZATION: normalize_query()")
    print("-" * 40)
    
    normalized = ai_engine.normalize_query("I have a STOMACH pain and feel sick")
    print(f"Code: ai_engine.normalize_query('I have a STOMACH pain and feel sick')")
    print(f"Returns: '{normalized}'")

def showcase_synonym_system():
    """Show how the synonym system works"""
    
    print("\n\n🧠 SYNONYM SYSTEM SHOWCASE")
    print("=" * 60)
    
    print("\n📚 Disease Synonyms Database:")
    print("-" * 30)
    
    # Show some key synonyms
    key_synonyms = {
        'fever': ai_engine.disease_synonyms.get('fever', []),
        'anxiety': ai_engine.disease_synonyms.get('anxiety', []),
        'acidity': ai_engine.disease_synonyms.get('acidity', []),
        'diabetes': ai_engine.disease_synonyms.get('diabetes', [])
    }
    
    for disease, synonyms in key_synonyms.items():
        print(f"'{disease}' → {synonyms}")
    
    print("\n🔍 Symptom Keywords Mapping:")
    print("-" * 30)
    
    for keyword, diseases in ai_engine.symptom_keywords.items():
        print(f"'{keyword}' → {diseases}")

def showcase_confidence_system():
    """Demonstrate the confidence scoring system"""
    
    print("\n\n🎯 CONFIDENCE SYSTEM SHOWCASE")
    print("=" * 60)
    
    test_cases = [
        ("fever", "Exact match in database"),
        ("mental stress", "Synonym mapping"),
        ("diabetis", "Typo correction via fuzzy matching"),
        ("breathing issues", "Keyword-based inference"),
        ("xyz unknown disease", "No matches found")
    ]
    
    for query, description in test_cases:
        ailments, confidence, method = ai_engine.get_ai_suggestions(query)
        
        print(f"\nQuery: '{query}'")
        print(f"Description: {description}")
        print(f"Confidence: {confidence.upper()}")
        print(f"Method: {method}")
        print(f"Results: {len(ailments)} suggestions")
        
        if ailments:
            print(f"Top Result: {ailments[0].name}")

def showcase_practical_examples():
    """Show practical real-world examples"""
    
    print("\n\n🌟 PRACTICAL EXAMPLES")
    print("=" * 60)
    
    real_world_queries = [
        "I can't sleep",
        "my head hurts",
        "stomach is upset", 
        "feeling stressed",
        "skin is itchy",
        "blood sugar high",
        "joint pain",
        "breathing difficulty"
    ]
    
    print("\n🗣️ Natural Language Queries:")
    print("-" * 30)
    
    for query in real_world_queries:
        ailments, confidence, method = ai_engine.get_ai_suggestions(query)
        
        if ailments:
            remedy = ailments[0].remedies.first()
            remedy_name = remedy.name if remedy else "No remedy available"
            
            print(f"User says: '{query}'")
            print(f"   AI finds: {ailments[0].name}")
            print(f"   Suggests: {remedy_name}")
            print()

def show_code_structure():
    """Show the AI engine code structure"""
    
    print("\n\n🏗️ AI ENGINE CODE STRUCTURE")
    print("=" * 60)
    
    print("""
📁 AI Engine Components:

1. AyurvedicAIEngine Class:
   ├── __init__() - Initialize synonyms and keywords
   ├── normalize_query() - Clean and prepare search terms
   ├── calculate_similarity() - Fuzzy string matching
   ├── find_exact_matches() - Direct database search
   ├── find_synonym_matches() - Synonym mapping
   ├── find_fuzzy_matches() - Typo tolerance
   ├── find_keyword_matches() - Symptom recognition
   ├── get_ai_suggestions() - Main AI function
   └── get_general_suggestions() - Fallback options

2. Data Structures:
   ├── disease_synonyms{} - Maps diseases to alternative names
   ├── symptom_keywords{} - Maps symptoms to related diseases
   └── confidence levels - HIGH, MEDIUM, LOW, NONE

3. Integration:
   ├── views.py - Web interface integration
   ├── templates/ - UI with confidence indicators
   └── CSS - Styling for AI features
    """)

def main():
    """Run all showcases"""
    
    showcase_core_ai_functions()
    showcase_synonym_system()
    showcase_confidence_system()
    showcase_practical_examples()
    show_code_structure()
    
    print("\n\n🎉 AI CODE SHOWCASE COMPLETED!")
    print("=" * 60)
    print("The AI engine combines multiple techniques:")
    print("✅ Exact matching for known diseases")
    print("✅ Synonym recognition for alternative terms")
    print("✅ Fuzzy matching for typo tolerance")
    print("✅ Keyword inference for symptom mapping")
    print("✅ Confidence scoring for result quality")
    print("✅ Natural language understanding")

if __name__ == "__main__":
    main()
