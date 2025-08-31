from .models import Post
from django.db.models import signals
from django.dispatch import receiver
from django.contrib.auth.models import User

# @receiver(signals.pre_delete,sender=Post)
# def delete_user(sender,instance,**kwargs):
#     print('Instance=',instance)
#     print('Sender=',sender)
#     print('Kwargs=',kwargs)
#     print('Instance.user=',instance.user)
#     if instance.user:
#         instance.user.delete()
#     else:
#         print('user not found')

# @receiver(signals.pre_delete, sender=User)
# def preserve_posts_on_user_deletion(sender, instance, **kwargs):
#     # Get all posts associated with the user being deleted
#     user_posts = Post.objects.filter(user=instance)
#     for post in user_posts:
#         # Set the user field to None instead of deleting the post
#         post.user = None
#         post.save()
#     print(f"User {instance.username} deleted, but their posts were preserved.")

