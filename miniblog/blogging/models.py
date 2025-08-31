from django.db import models

# Create your models here.


class Blog(models.Model):
   title = models.CharField(max_length=100, blank=False, null=False)   # CharField with constraints
   description = models.TextField(blank=True, null=True) 
   profile_picture = models.ImageField(upload_to='profile_pictures/',max_length=250, blank=True, null=True)
