from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from .models import Feedback

User = get_user_model()

class DoshaTestForm(forms.Form):
    # Define choices for the questions
    DOSHA_CHOICES = [
        ('vata', 'Vata'),
        ('pitta', 'Pitta'),
        ('kapha', 'Kapha'),
    ]

    # Question 1: Body Frame
    q1 = forms.ChoiceField(
        label="1. My body frame is typically:",
        choices=[
            ('vata', 'Slender and light'),
            ('pitta', 'Medium and muscular'),
            ('kapha', 'Broad and sturdy'),
        ],
        widget=forms.RadioSelect,
        required=True
    )

    # Question 2: Energy Levels
    q2 = forms.ChoiceField(
        label="2. My energy levels are usually:",
        choices=[
            ('vata', 'Variable, comes in bursts'),
            ('pitta', 'High and focused'),
            ('kapha', 'Steady and enduring'),
        ],
        widget=forms.RadioSelect,
        required=True
    )

    # Question 3: Reaction to Weather
    q3 = forms.ChoiceField(
        label="3. I am most uncomfortable in:",
        choices=[
            ('vata', 'Cold, dry, and windy weather'),
            ('pitta', 'Hot weather'),
            ('kapha', 'Cool, damp, and cloudy weather'),
        ],
        widget=forms.RadioSelect,
        required=True
    )

    # Question 4: Sleep Pattern
    q4 = forms.ChoiceField(
        label="4. My sleep pattern is:",
        choices=[
            ('vata', 'Light and often interrupted'),
            ('pitta', 'Sound and moderate in duration'),
            ('kapha', 'Deep, long, and sometimes excessive'),
        ],
        widget=forms.RadioSelect,
        required=True
    )

    # Question 5: Temperament
    q5 = forms.ChoiceField(
        label="5. Under stress, I tend to become:",
        choices=[
            ('vata', 'Anxious and worried'),
            ('pitta', 'Irritable and impatient'),
            ('kapha', 'Withdrawn and complacent'),
        ],
        widget=forms.RadioSelect,
        required=True
    )

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(required=True, label="Full Name")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "first_name", "email", "password1", "password2")

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['rating', 'comments']
        widgets = {
            'rating': forms.NumberInput(attrs={'min': 1, 'max': 5}),
        }


