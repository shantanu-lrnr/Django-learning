from django.db import models

# Create your models here.

class Post(models.Model):
    title = models.CharField(max_length=70)
    desc = models.TextField(blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pictures/',max_length=250, blank=True, null=True)
    