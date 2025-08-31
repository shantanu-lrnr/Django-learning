from django.dispatch import Signal,receiver

notification = Signal()

# @receiver(notification)
# def show_notification(sender,request,**kwargs):
#     print(sender)
#     print(request)
#     print(kwargs)
#     print("Notifications")

# @receiver(notification)
# def show_notification(sender,**kwargs):
#     print(sender)
#     print(kwargs)
#     print("Notifications")

@receiver(notification)
def show_notification(sender,request,user,age,**kwargs):
    print(sender)
    print(request)
    print(user)
    print(age)
    print(kwargs)
    print("Notifications")
    