from django.contrib import admin
from .models import Blog
from django.utils.html import format_html

# Register your models here.


@admin.register(Blog)
class AdminBlog(admin.ModelAdmin):
    list_display = ('id','title','description','profile_picture','profile_picture_display')

    def profile_picture_display(self, obj):
        if obj.profile_picture:
            return format_html('<img src="{}" width="300" height=300" style="object-fit: cover;"/>', obj.profile_picture.url)
        return "No Image"
    
    profile_picture_display.short_description = 'Profile Picture'