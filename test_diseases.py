#!/usr/bin/env python
"""
Quick test script to verify disease and remedy data
"""
import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ayurvedic.settings')
django.setup()

from app.models import Ailment, Remedy

def test_disease_data():
    print("=== Ayurveda Disease Database Test ===\n")
    
    # Get counts
    total_ailments = Ailment.objects.count()
    total_remedies = Remedy.objects.count()
    
    print(f"📊 Database Statistics:")
    print(f"   Total Diseases: {total_ailments}")
    print(f"   Total Remedies: {total_remedies}")
    print(f"   Average Remedies per Disease: {total_remedies/total_ailments:.1f}")
    
    print(f"\n🔍 Sample Diseases and Their Remedies:")
    
    # Test some specific diseases
    test_diseases = ['Fever', 'Diabetes', 'Headache', 'Arthritis', 'Asthma']
    
    for disease_name in test_diseases:
        try:
            disease = Ailment.objects.get(name=disease_name)
            remedies = disease.remedies.all()
            print(f"\n🌿 {disease.name}:")
            print(f"   Description: {disease.description}")
            print(f"   Remedies ({remedies.count()}):")
            
            for remedy in remedies:
                print(f"   • {remedy.name}")
                print(f"     Usage: {remedy.usage}")
                
        except Ailment.DoesNotExist:
            print(f"   ❌ {disease_name} not found")
    
    print(f"\n📋 All Available Diseases:")
    diseases = Ailment.objects.all().order_by('name')
    for i, disease in enumerate(diseases, 1):
        remedy_count = disease.remedies.count()
        print(f"{i:2d}. {disease.name} ({remedy_count} remedies)")
    
    print(f"\n✅ Test completed successfully!")
    print(f"Your Ayurveda application has {total_ailments} diseases with {total_remedies} natural remedies!")

if __name__ == "__main__":
    test_disease_data()
