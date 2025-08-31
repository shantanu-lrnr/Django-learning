from django.contrib.auth.signals import user_logged_in,user_logged_out,user_login_failed
from django.contrib.auth.models import User
from django.dispatch import receiver
from django.db.models.signals import pre_init,post_init,pre_save,post_save,pre_delete,post_delete,pre_migrate,post_migrate
from django.core.signals import request_started,request_finished,got_request_exception
from django.db.backends.signals import connection_created
from django.contrib.auth import logout

# count = 0
# @receiver(user_logged_in,sender=User)
# def login_success(sender,request,user,**kwargs):   
#     # global count
#     # count +=1
#     # print(count)
#     # if count>2:
#     #     logout(request)       
#     print('--------------------------------')
#     print('Logged-in signal.............Run Intro')            #####receiver reaction after getting the signal
#     print('Sender:',sender)
#     print('Request:',request)
#     print('User:',user)
#     print('kwargs:',kwargs)
# user_logged_in.connect(login_success,sender=User)

# @receiver(user_logged_out,sender=User)
# def log_out(sender,request,user,**kwargs):
#     print('--------------------------------')
#     print('Logged-out signal.............Run Outro')
#     print('Sender:',sender)
#     print('Request:',request)
#     print('User:',user.id)
#     print('kwargs:',kwargs)
# user_logged_out.connect(log_out,sender=User)

# @receiver(user_login_failed)
# def login_failed(sender,credentials,request,**kwargs):
#     print('--------------------------------')
#     print('Login failed signal.....')
#     print('Sender:',sender)
#     print('Credentials:',credentials)
#     print('Request:',request)
#     print('kwargs:',kwargs)
# user_login_failed.connect(login_failed)

# @receiver(pre_save,sender=User)
# def at_beginning_save(sender,instance,**kwargs):
#     print('--------------------------------')
#     print('Pre Save signal.....')
#     print('Sender:',sender)
#     print('Instance:',instance)
#     print('kwargs:',kwargs)
# pre_save.connect(at_beginning_save,sender=User)

# @receiver(post_save,sender=User)
# def at_ending_save(sender,instance,created,**kwargs):
#     if created:
#         print('--------------------------------')
#         print('Post Save signal.....')
#         print('New record ')
#         print('Sender:',sender)
#         print('Instance:',instance)
#         print('created:',created)
#         print('kwargs:',kwargs)
#     else:
#         print('--------------------------------')
#         print('Post Save signal.....')
#         print('Update record ')
#         print('Sender:',sender)
#         print('Instance:',instance)
#         print('created:',created)
#         print('kwargs:',kwargs)
    
# pre_save.connect(at_ending_save,sender=User)


# @receiver(pre_delete,sender=User)
# def at_beginning_delete(sender,instance,**kwargs):
#     print('--------------------------------')
#     print('Pre Delete signal.....')
#     print('Sender:',sender)
#     print('Instance:',instance)
#     print('kwargs:',kwargs)
# pre_delete.connect(at_beginning_delete,sender=User)

# @receiver(post_delete,sender=User)
# def at_ending_delete(sender,instance,**kwargs):
#     print('--------------------------------')
#     print('Post Delete signal.....')
#     print('Sender:',sender)
#     print('Instance:',instance)
#     print('kwargs:',kwargs)
# post_delete.connect(at_ending_delete,sender=User)


# @receiver(pre_init,sender=User)
# def at_beginning_init(sender,*args,**kwargs):
#     print('--------------------------------')
#     print('Pre Init signal.....')
#     print('Sender:',sender)
#     print('Args:',args)
#     print('kwargs:',kwargs)
# pre_init.connect(at_beginning_init,sender=User)

# @receiver(post_init,sender=User)
# def at_ending_init(sender,*args,**kwargs):
#     print('--------------------------------')
#     print('Post Init signal.....')
#     print('Sender:',sender)
#     print('Args:',args)
#     print('kwargs:',kwargs)
# post_init.connect(at_ending_init,sender=User)

# @receiver(request_started)
# def at_beginning_request(sender,environ,**kwargs):
#     print('--------------------------------')
#     print('Begging request ..........')
#     print('Sender:',sender)
#     print('environ:',environ)
#     print('kwargs:',kwargs)
# request_started.connect(at_beginning_request)

# @receiver(request_finished)
# def at_ending_request(sender,**kwargs):
#     print('--------------------------------')
#     print('Ending request ..........')
#     print('Sender:',sender)
#     print('kwargs:',kwargs)
# request_finished.connect(at_ending_request)

@receiver(got_request_exception)
def at_req_exception(sender,request,**kwargs):
    print('--------------------------------')
    print('at request exception..........')
    print('Sender:',sender)
    print('Request:',request)
    print('kwargs:',kwargs)
# got_request_exception.connect(at_req_exception)


# @receiver(pre_migrate)
# def before_install_app(sender,app_config,verbosity,interactive,using,plan,apps,**kwargs):
#     print('--------------------------------')
#     print('before install app..........')
#     print('Sender:',sender)
#     print('App_config:',app_config)
#     print('Verbosity:',verbosity)
#     print('Interactive:',interactive)
#     print('Using:',using)
#     print('Plan:',plan)
#     print('App:',apps)
#     print('kwargs:',kwargs)
# pre_migrate.connect(before_install_app)

# @receiver(post_migrate)
# def at_end_migrate_flush(sender,app_config,verbosity,interactive,using,plan,apps,**kwargs):
#     print('--------------------------------')
#     print('at_end_migrate_flush..........')
#     print('Sender:',sender)
#     print('App_config:',app_config)
#     print('Verbosity:',verbosity)
#     print('Interactive:',interactive)
#     print('Using:',using)
#     print('Plan:',plan)
#     print('App:',apps)
#     print('kwargs:',kwargs)
# post_migrate.connect(at_end_migrate_flush)

@receiver(connection_created)
def conn_db(sender,connection,**kwargs):
    print('-----------------------------')
    print('Initial connection to the database....')
    print('Sender:',sender)
    print('Connection:',connection)
    print('Kwargs:',kwargs)

# connection_created.connect(conn_db)
