from django.contrib import admin
from django.urls import path
from django.views.generic.base import RedirectView
from app import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='home/', permanent=True)),
    path('home/', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('feedback/', views.feedback, name='feedback'),
    path('remedies/', views.remedies, name='remedies'),
    path('dosha-test/', views.dosha_test, name='dosha_test'),
    path('edit-dosha-test/', views.edit_dosha_test, name='edit_dosha_test'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),  # Remove template_name
]
