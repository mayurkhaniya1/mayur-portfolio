from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    path('services/', views.services_view, name='services'),
    path('projects/', views.projects_view, name='projects'),
    path('contact/', views.contact_view, name='contact'),
    path('booking/', views.booking_view, name='booking'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    
    # REST API endpoints
    path('api/chatbot/', views.chatbot_api, name='chatbot_api'),
]
