from django.contrib import admin
from .models import User
from django.utils.html import format_html


# Register your models here.
@admin.register(User)
class AdminForm(admin.ModelAdmin):
    # list_display = ['id','name','email','phone','user_status','country','state','zip_code','profile_picture','profile_picture_display']
    list_display = ['id','name','email','phone','user_status','country','state','zip_code','profile_picture_display']

    def profile_picture_display(self, obj):
        if obj.profile_picture:
            return format_html('<img src="{}" width="300" height=300" style="object-fit: cover;"/>', obj.profile_picture.url)
        return "No Image"
    
    profile_picture_display.short_description = 'Profile Picture'