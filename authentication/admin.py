from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'email', 'first_name', 'last_name', 'title', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ('Extra Profile Info', {'fields': ('bio', 'profile_picture', 'title', 'github_url', 'linkedin_url', 'twitter_url', 'whatsapp_number')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Extra Profile Info', {'fields': ('first_name', 'last_name', 'email', 'title', 'bio')}),
    )


admin.site.register(CustomUser, CustomUserAdmin)
