from django import forms
from .models import ContactMessage, AppointmentBooking
import datetime


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 bg-white/5 border border-white/10 rounded-xl focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 text-white placeholder-gray-400 focus:outline-none transition duration-200',
                'placeholder': 'Your name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full px-4 py-3 bg-white/5 border border-white/10 rounded-xl focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 text-white placeholder-gray-400 focus:outline-none transition duration-200',
                'placeholder': 'name@example.com'
            }),
            'subject': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 bg-white/5 border border-white/10 rounded-xl focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 text-white placeholder-gray-400 focus:outline-none transition duration-200',
                'placeholder': 'How can Mayur help?'
            }),
            'message': forms.Textarea(attrs={
                'class': 'w-full px-4 py-3 bg-white/5 border border-white/10 rounded-xl focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 text-white placeholder-gray-400 focus:outline-none transition duration-200',
                'placeholder': 'Describe your automation project or requirements in detail...',
                'rows': 5
            }),
        }


class AppointmentBookingForm(forms.ModelForm):
    class Meta:
        model = AppointmentBooking
        fields = ['name', 'email', 'whatsapp_number', 'date', 'time_slot', 'notes']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 bg-white/5 border border-white/10 rounded-xl focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 text-white placeholder-gray-400 focus:outline-none transition duration-200',
                'placeholder': 'Your name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full px-4 py-3 bg-white/5 border border-white/10 rounded-xl focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 text-white placeholder-gray-400 focus:outline-none transition duration-200',
                'placeholder': 'name@example.com'
            }),
            'whatsapp_number': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 bg-white/5 border border-white/10 rounded-xl focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 text-white placeholder-gray-400 focus:outline-none transition duration-200',
                'placeholder': '+1234567890 (optional)'
            }),
            'date': forms.DateInput(attrs={
                'class': 'w-full px-4 py-3 bg-white/5 border border-white/10 rounded-xl focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 text-white focus:outline-none transition duration-200',
                'type': 'date'
            }),
            'time_slot': forms.Select(attrs={
                'class': 'w-full px-4 py-3 bg-white/5 border border-white/10 rounded-xl focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 text-white focus:outline-none transition duration-200'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'w-full px-4 py-3 bg-white/5 border border-white/10 rounded-xl focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 text-white placeholder-gray-400 focus:outline-none transition duration-200',
                'placeholder': 'Explain what you would like to discuss (e.g., e-commerce automation, WhatsApp bots, backend APIs)...',
                'rows': 3
            }),
        }

    def clean_date(self):
        date = self.cleaned_data.get('date')
        if date < datetime.date.today():
            raise forms.ValidationError("You cannot book an appointment in the past!")
        return date
