"""
AI-Powered Ayurvedic Remedy Suggestion Engine
This module provides intelligent remedy suggestions using pattern matching and similarity algorithms.
"""

import re
from difflib import SequenceMatcher
from django.db.models import Q
from .models import Disease, Remedy


class AyurvedicAIEngine:
    """AI Engine for intelligent remedy suggestions"""
    
    def __init__(self):
        # Common disease synonyms and variations
        self.disease_synonyms = {
            # Fever variations
            'fever': ['temperature', 'pyrexia', 'high fever', 'low fever', 'viral fever', 'bacterial fever'],
            'cold': ['common cold', 'flu', 'influenza', 'runny nose', 'nasal congestion'],
            'cough': ['dry cough', 'wet cough', 'persistent cough', 'chronic cough'],
            
            # Digestive issues
            'acidity': ['acid reflux', 'heartburn', 'gastritis', 'stomach acid'],
            'indigestion': ['dyspepsia', 'stomach upset', 'digestive problems'],
            'constipation': ['irregular bowel', 'hard stool', 'difficulty passing stool'],
            'diarrhea': ['loose stool', 'watery stool', 'stomach upset', 'loose motion'],
            
            # Pain conditions
            'headache': ['migraine', 'head pain', 'tension headache', 'cluster headache'],
            'arthritis': ['joint pain', 'rheumatism', 'joint inflammation', 'stiff joints'],
            'back pain': ['lower back pain', 'spine pain', 'backache'],
            
            # Mental health
            'anxiety': ['stress', 'nervousness', 'panic', 'worry', 'tension'],
            'depression': ['sadness', 'low mood', 'melancholy', 'mental depression'],
            'insomnia': ['sleeplessness', 'sleep disorder', 'difficulty sleeping'],
            
            # Respiratory
            'asthma': ['breathing difficulty', 'wheezing', 'shortness of breath'],
            'bronchitis': ['chest congestion', 'lung infection'],
            
            # Skin conditions
            'acne': ['pimples', 'skin breakouts', 'facial acne'],
            'eczema': ['skin rash', 'dermatitis', 'skin inflammation'],
            
            # Chronic conditions
            'diabetes': ['high blood sugar', 'blood glucose', 'diabetic'],
            'hypertension': ['high blood pressure', 'high bp', 'elevated blood pressure'],
            'obesity': ['overweight', 'weight gain', 'excess weight'],
            
            # Women's health
            'menstrual problems': ['period problems', 'irregular periods', 'menstrual pain'],
            'pcos': ['polycystic ovary', 'hormonal imbalance'],
            
            # General symptoms
            'fatigue': ['tiredness', 'weakness', 'exhaustion', 'low energy'],
            'nausea': ['vomiting', 'morning sickness', 'stomach nausea'],
        }
        
        # Common symptom keywords that might indicate specific conditions
        self.symptom_keywords = {
            'pain': ['headache', 'arthritis', 'back pain', 'joint pain'],
            'stomach': ['acidity', 'indigestion', 'gastritis', 'ulcer'],
            'breathing': ['asthma', 'bronchitis', 'cough'],
            'skin': ['acne', 'eczema', 'psoriasis', 'rash'],
            'sleep': ['insomnia', 'sleep disorders'],
            'blood': ['diabetes', 'hypertension', 'anemia'],
            'mental': ['anxiety', 'depression', 'stress'],
        }

    def normalize_query(self, query):
        """Normalize the search query for better matching"""
        if not query:
            return ""
        
        # Convert to lowercase and remove extra spaces
        query = query.lower().strip()
        
        # Remove common words that don't add meaning
        stop_words = ['the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by']
        words = query.split()
        words = [word for word in words if word not in stop_words]
        
        return ' '.join(words)

    def calculate_similarity(self, text1, text2):
        """Calculate similarity between two text strings"""
        return SequenceMatcher(None, text1.lower(), text2.lower()).ratio()

    def find_exact_matches(self, query):
        """Find exact matches in the database"""
        normalized_query = self.normalize_query(query)
        
        # Search in disease names, descriptions, and symptoms
        exact_matches = Disease.objects.filter(
            Q(name__icontains=normalized_query) |
            Q(description__icontains=normalized_query) |
            Q(symptoms__icontains=normalized_query)
        ).distinct()
        
        return exact_matches

    def find_synonym_matches(self, query):
        """Find matches using synonym mapping"""
        normalized_query = self.normalize_query(query)
        synonym_matches = set()
        
        # Check if query matches any synonyms
        for main_disease, synonyms in self.disease_synonyms.items():
            if normalized_query in synonyms or any(syn in normalized_query for syn in synonyms):
                # Find the main disease in database
                matches = Disease.objects.filter(name__icontains=main_disease)
                synonym_matches.update(matches)
            
            # Also check if main disease is in query
            if main_disease in normalized_query:
                matches = Disease.objects.filter(name__icontains=main_disease)
                synonym_matches.update(matches)
        
        return list(synonym_matches)

    def find_fuzzy_matches(self, query, threshold=0.6):
        """Find fuzzy matches using similarity scoring"""
        normalized_query = self.normalize_query(query)
        all_ailments = Disease.objects.all()
        fuzzy_matches = []
        
        for ailment in all_ailments:
            # Calculate similarity with name
            name_similarity = self.calculate_similarity(normalized_query, ailment.name)
            
            # Calculate similarity with description words
            desc_words = ailment.description.lower().split()
            max_desc_similarity = 0
            for word in desc_words:
                if len(word) > 3:  # Only consider meaningful words
                    similarity = self.calculate_similarity(normalized_query, word)
                    max_desc_similarity = max(max_desc_similarity, similarity)
            
            # Use the higher similarity score
            final_similarity = max(name_similarity, max_desc_similarity)
            
            if final_similarity >= threshold:
                fuzzy_matches.append((ailment, final_similarity))
        
        # Sort by similarity score (highest first)
        fuzzy_matches.sort(key=lambda x: x[1], reverse=True)
        return [match[0] for match in fuzzy_matches]

    def find_keyword_matches(self, query):
        """Find matches based on symptom keywords"""
        normalized_query = self.normalize_query(query)
        keyword_matches = set()
        
        for keyword, related_diseases in self.symptom_keywords.items():
            if keyword in normalized_query:
                for disease in related_diseases:
                    matches = Disease.objects.filter(name__icontains=disease)
                    keyword_matches.update(matches)
        
        return list(keyword_matches)

    def get_ai_suggestions(self, query, max_results=10):
        """
        Main method to get AI-powered remedy suggestions
        Returns a tuple: (ailments, confidence_level, suggestion_type)
        """
        if not query or len(query.strip()) < 2:
            return [], 'low', 'none'
        
        # Step 1: Try exact matches first
        exact_matches = self.find_exact_matches(query)
        if exact_matches.exists():
            return list(exact_matches[:max_results]), 'high', 'exact'
        
        # Step 2: Try synonym matches
        synonym_matches = self.find_synonym_matches(query)
        if synonym_matches:
            return synonym_matches[:max_results], 'high', 'synonym'
        
        # Step 3: Try fuzzy matches
        fuzzy_matches = self.find_fuzzy_matches(query, threshold=0.5)
        if fuzzy_matches:
            return fuzzy_matches[:max_results], 'medium', 'fuzzy'
        
        # Step 4: Try keyword matches
        keyword_matches = self.find_keyword_matches(query)
        if keyword_matches:
            return keyword_matches[:max_results], 'medium', 'keyword'
        
        # Step 5: If nothing found, try very loose fuzzy matching
        loose_matches = self.find_fuzzy_matches(query, threshold=0.3)
        if loose_matches:
            return loose_matches[:max_results], 'low', 'loose'
        
        return [], 'none', 'none'

    def get_general_suggestions(self):
        """Get general health suggestions when no specific match is found"""
        general_conditions = [
            'Common Cold', 'Fever', 'Headache', 'Acidity', 'Indigestion', 
            'Anxiety', 'Insomnia', 'Fatigue', 'Cough'
        ]
        
        suggestions = []
        for condition in general_conditions:
            ailment = Disease.objects.filter(name__icontains=condition).first()
            if ailment:
                suggestions.append(ailment)
        
        return suggestions[:6]  # Return top 6 general suggestions


# Global instance
ai_engine = AyurvedicAIEngine()
