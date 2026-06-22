from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    bio = models.TextField(blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    
    # Social URLs
    github_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    whatsapp_number = models.CharField(max_length=20, blank=True, null=True, help_text="WhatsApp contact format: +1234567890")
    
    title = models.CharField(max_length=100, default="AI Automation Engineer & Django Developer")
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.username})"
