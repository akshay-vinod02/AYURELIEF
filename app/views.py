from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Disease, Remedy, DoshaTest, DoshaQuestion, Contact, UserActivityLog
from .forms import DoshaTestForm, CustomUserCreationForm, FeedbackForm
from django.db.models import Q
from django.core.mail import send_mail

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        try:
            Contact.objects.create(name=name, email=email, message=message)
            send_mail(
                subject=f"New message from {name}",
                message=f"From: {name} <{email}>\n\n{message}",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_EMAIL],
                fail_silently=False,
            )
            messages.success(request, "Your message has been sent successfully!")
        except Exception as e:
            messages.error(request, f"Error sending email: {e}")

        return redirect('contact')

    return render(request, 'contact.html')

@login_required
def remedies(request):
    dosha_test = None
    try:
        dosha_test = request.user.doshatest
    except DoshaTest.DoesNotExist:
        messages.info(request, "Please complete your Dosha Test to get personalized remedy suggestions.")
        return redirect('dosha_test')

    # Get search query - changed from 'q' to 'search' to match your template
    query = request.GET.get('search')
    
    # Debug print to check if query is received
    print(f"DEBUG: Search query received: '{query}'")
    print(f"DEBUG: Total diseases in DB: {Disease.objects.all().count()}")
    print(f"DEBUG: Total remedies in DB: {Remedy.objects.all().count()}")
    
    if query:
        # Find diseases/ailments that match the search
        ailments = Disease.objects.filter(
            Q(name__icontains=query) |
            Q(symptoms__icontains=query)
        ).distinct()
        
        # Find all remedies for matching diseases
        all_remedies = Remedy.objects.filter(
            Q(disease__name__icontains=query) |
            Q(remedy_name__icontains=query) |
            Q(disease__symptoms__icontains=query)
        ).select_related('disease').distinct()
        
        # Set confidence level based on results
        if ailments.exists():
            confidence_level = 'high'
            suggestion_type = 'exact'
        elif all_remedies.exists():
            confidence_level = 'medium'
            suggestion_type = 'fuzzy'
        else:
            confidence_level = 'low'
            suggestion_type = 'keyword'
            
        # Debug print results
        print(f"DEBUG: Found {ailments.count()} ailments, {all_remedies.count()} remedies")
        
    else:
        ailments = Disease.objects.none()
        all_remedies = Remedy.objects.none()
        confidence_level = None
        suggestion_type = None

    # Prepare general suggestions if no specific results found
    general_suggestions = []
    if query and not ailments.exists() and not all_remedies.exists():
        # Get some popular diseases as general suggestions
        general_suggestions = Disease.objects.all()[:6]

    context = {
        'ailments': ailments,
        'all_remedies': all_remedies,
        'search_query': query,
        'confidence_level': confidence_level,
        'suggestion_type': suggestion_type,
        'general_suggestions': general_suggestions,
        'dosha_test_result': dosha_test.result if dosha_test else None,
    }
    return render(request, 'remedies.html', context)

@login_required
def dosha_test(request):
    questions = DoshaQuestion.objects.all().order_by('question_text')
    if request.method == 'POST':
        form = DoshaTestForm(request.POST)
        if form.is_valid():
            scores = {'vata': 0, 'pitta': 0, 'kapha': 0}
            for key, value in form.cleaned_data.items():
                scores[value] += 1

            result = max(scores, key=scores.get)

            # Calculate percentages for display
            total_questions = sum(scores.values())
            score_percentages = {
                'vata': (scores['vata'] / total_questions) * 100 if total_questions > 0 else 0,
                'pitta': (scores['pitta'] / total_questions) * 100 if total_questions > 0 else 0,
                'kapha': (scores['kapha'] / total_questions) * 100 if total_questions > 0 else 0,
            }

            # Calculate SVG stroke-dasharray values (circumference = 2 * π * r = 502)
            svg_values = {
                'vata': (score_percentages['vata'] / 100) * 502,
                'pitta': (score_percentages['pitta'] / 100) * 502,
                'kapha': (score_percentages['kapha'] / 100) * 502,
            }

            # Save or update user's dosha test
            DoshaTest.objects.update_or_create(
                user=request.user,
                defaults={
                    'vata_score': scores['vata'],
                    'pitta_score': scores['pitta'],
                    'kapha_score': scores['kapha'],
                    'result': result.capitalize(),
                }
            )

            # Render result.html with all calculated values
            return render(request, 'result.html', {
                'result': result.capitalize(),
                'scores': scores,
                'score_percentages': score_percentages,
                'svg_values': svg_values
            })
    else:
        form = DoshaTestForm()

    return render(request, 'dosha_test.html', {'form': form})

@login_required
def edit_dosha_test(request):
    dosha_test = get_object_or_404(DoshaTest, user=request.user)

    if request.method == 'POST':
        form = DoshaTestForm(request.POST)
        if form.is_valid():
            scores = {'vata': 0, 'pitta': 0, 'kapha': 0}
            for key, value in form.cleaned_data.items():
                scores[value] += 1
            
            result = max(scores, key=scores.get)

            dosha_test.vata_score = scores['vata']
            dosha_test.pitta_score = scores['pitta']
            dosha_test.kapha_score = scores['kapha']
            dosha_test.result = result.capitalize()
            dosha_test.save()

            messages.success(request, f"Your Dosha profile has been updated to {result.capitalize()}.")
            return redirect('remedies')
    else:
        form = DoshaTestForm()

    context = {
        'form': form,
        'dosha_test': dosha_test
    }
    return render(request, 'edit_dosha_test.html', context)

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserActivityLog.objects.create(user=user, activity_type='account_creation')
            messages.success(request, "Registration successful. Please log in from the top navigation bar.")
            return redirect('home')
        else:
            messages.error(request, "Unsuccessful registration. Please correct the errors below.")
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})

def logout_view(request):
    """Custom logout view that handles both GET and POST requests"""
    if request.method == 'POST':
        logout(request)
        messages.success(request, "You have been successfully logged out.")
        return redirect('home')
    else:
        return redirect('home')

@login_required
def feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.name = request.user.first_name  # Assuming user has a first_name
            feedback.email = request.user.email
            feedback.save()
            messages.success(request, 'Thank you for your feedback!')
            return redirect('feedback')  # Redirect to a different page after success
    else:
        form = FeedbackForm()
    return render(request, 'feedback.html', {'form': form})


