from django.dispatch import Signal,receiver
from django.core.cache import cache

notification = Signal()

@receiver(notification)
def show_notification(sender,request,**kwargs):
    if not request.user.is_authenticated:
        cache.set('message','you can signup or login to start blogging',60*60*24)
    


    
    