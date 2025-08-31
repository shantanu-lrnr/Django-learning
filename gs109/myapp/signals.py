from .models import Page
from django.db.models.signals import post_delete
from django.dispatch import receiver

@receiver(post_delete,sender=Page)
def delete_related_user(sender,instance,**kwargs):
    print('Page Post Delete')
    print('Instance:',instance)
    print('Sender:',sender)
    print('Kwargs:',kwargs)
    print(instance.user)
    print(type(instance.user))
    instance.user.delete()