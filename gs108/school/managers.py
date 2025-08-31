from django.db.models.manager import Manager
from django.db import models


class CustomManager(models.Manager):
    def get_stu_roll_range(self,r1,r2):
        return super().get_queryset().filter(roll__range=(r1,r2)).order_by('id')
    
    def get_exact_row(self,r):
        return super().get_queryset().filter(roll=r)
    def start_with(self,r):
        return super().get_queryset().filter(name__startswith=r)
    
    
    
