from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
import json

from .models import Service, Project, Testimonial, ContactMessage, AppointmentBooking
from .forms import ContactForm, AppointmentBookingForm
from blog.models import BlogPost


def home_view(request):
    services = Service.objects.all()[:6]
    projects = Project.objects.all()[:3]
    testimonials = Testimonial.objects.all()[:4]
    latest_posts = BlogPost.objects.filter(status='published').order_by('-created_at')[:3]
    
    contact_form = ContactForm()
    booking_form = AppointmentBookingForm()
    
    context = {
        'services': services,
        'projects': projects,
        'testimonials': testimonials,
        'latest_posts': latest_posts,
        'contact_form': contact_form,
        'booking_form': booking_form,
        'active_page': 'home',
    }
    return render(request, 'main/home.html', context)


def about_view(request):
    testimonials = Testimonial.objects.all()
    context = {
        'testimonials': testimonials,
        'active_page': 'about',
    }
    return render(request, 'main/about.html', context)


def services_view(request):
    services = Service.objects.all()
    context = {
        'services': services,
        'active_page': 'services',
    }
    return render(request, 'main/services.html', context)


def projects_view(request):
    projects = Project.objects.all()
    context = {
        'projects': projects,
        'active_page': 'projects',
    }
    return render(request, 'main/projects.html', context)


def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'status': 'success', 'message': 'Thank you! Your message has been sent successfully.'})
            messages.success(request, "Thank you! Your message has been sent successfully.")
            return redirect('main:contact')
        else:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'status': 'error', 'errors': form.errors})
            messages.error(request, "Please correct the errors below.")
    else:
        form = ContactForm()
    
    return render(request, 'main/contact.html', {'form': form, 'active_page': 'contact'})


def booking_view(request):
    if request.method == 'POST':
        form = AppointmentBookingForm(request.POST)
        if form.is_valid():
            form.save()
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({
                    'status': 'success', 
                    'message': 'Your appointment has been requested! Mayur will follow up with you on WhatsApp/Email shortly.'
                })
            messages.success(request, "Your appointment has been requested! Mayur will follow up with you shortly.")
            return redirect('main:booking')
        else:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'status': 'error', 'errors': form.errors})
            messages.error(request, "There was an error in your booking request. Please check the fields.")
    else:
        form = AppointmentBookingForm()
        
    return render(request, 'main/booking.html', {'form': form, 'active_page': 'booking'})


@csrf_exempt
def chatbot_api(request):
    """
    REST API endpoint for the AI Assistant widget.
    Implements a responsive automation brain parsing questions and routing answers.
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'POST requests only'}, status=405)
        
    try:
        data = json.loads(request.body)
        user_message = data.get('message', '').strip().lower()
    except Exception:
        return JsonResponse({'error': 'Invalid request JSON'}, status=400)

    if not user_message:
        return JsonResponse({'reply': "Hello! I am Mayur's AI Assistant. How can I help you automate your business today?"})

    # Response mapping system
    reply = ""
    
    if any(k in user_message for k in ['hello', 'hi', 'hey', 'greetings']):
        reply = "Hi there! I'm Mayur's AI Assistant. Ask me about Mayur's projects, services, or book an appointment right here."
        
    elif any(k in user_message for k in ['services', 'what do you do', 'skills', 'expertise']):
        reply = ("Mayur specializes in: <br>"
                 "1. <strong>AI Automation</strong> (Custom AI WhatsApp bots, Auto-Lead systems)<br>"
                 "2. <strong>Django Backend Development</strong> (High-speed REST APIs, DB Design, MySQL, caching)<br>"
                 "3. <strong>E-commerce Automations</strong> (Automatic order syncing, inventory webhooks).")
                 
    elif any(k in user_message for k in ['project', 'whatsapp bot', 'logistics', 'study notes', 'lms']):
        reply = ("Mayur has engineered top-tier automation architectures: <br>"
                 "• <strong>AI WhatsApp Bot</strong>: Natural language customer routing & appointment bookings.<br>"
                 "• <strong>Logistics Automation</strong>: Real-time supply tracking and automated invoicing.<br>"
                 "• <strong>LMS & Study Share</strong>: Learning platforms serving custom course files & papers.<br>"
                 "Go to my <a href='/projects/' class='text-indigo-400 underline'>Projects page</a> to see more details!")
                 
    elif any(k in user_message for k in ['book', 'appointment', 'schedule', 'call', 'meeting', 'consultation']):
        reply = ("I can help with that! You can request a session directly on our "
                 "<a href='/booking/' class='text-indigo-400 underline'>Appointment Booking page</a>. "
                 "Just fill out your WhatsApp number and preferred time slot, and Mayur will confirm.")
                 
    elif any(k in user_message for k in ['contact', 'email', 'phone', 'reach', 'whatsapp']):
        reply = ("You can contact Mayur via: <br>"
                 "• Email: <a href='mailto:khaniyamayur920@gmail.com' class='text-indigo-400 underline'>khaniyamayur920@gmail.com</a><br>"
                 "• WhatsApp: Direct link on the footer widget.<br>"
                 "• Form: Send a message via our <a href='/contact/' class='text-indigo-400 underline'>Contact page</a>.")
                 
    elif any(k in user_message for k in ['django', 'python', 'mysql', 'database', 'rest api']):
        reply = ("Mayur's backend stack is built on Python Django, Django REST Framework, and MySQL. "
                 "He handles custom user security, database migrations, optimization, and REST API development.")
                 
    else:
        reply = ("Thanks for asking! I'm processing your query. That sounds like a perfect automation candidate. "
                 "You can discuss it in detail by booking a free consultation call here: "
                 "<a href='/booking/' class='text-indigo-400 underline'>Book Consultation</a>.")

    return JsonResponse({'reply': reply})


@login_required
def dashboard_view(request):
    """
    Custom admin panel dashboard for portfolio CRUD statistics, appointments, and contact messages.
    """
    total_messages = ContactMessage.objects.count()
    unread_messages = ContactMessage.objects.filter(is_read=False).count()
    total_bookings = AppointmentBooking.objects.count()
    pending_bookings = AppointmentBooking.objects.filter(status='pending').count()
    
    recent_bookings = AppointmentBooking.objects.all().order_by('-created_at')[:5]
    recent_messages = ContactMessage.objects.all().order_by('-created_at')[:5]
    
    context = {
        'total_messages': total_messages,
        'unread_messages': unread_messages,
        'total_bookings': total_bookings,
        'pending_bookings': pending_bookings,
        'recent_bookings': recent_bookings,
        'recent_messages': recent_messages,
        'active_page': 'dashboard',
    }
    return render(request, 'admin_custom/dashboard.html', context)
