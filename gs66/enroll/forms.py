from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm,UserChangeForm
from django import forms


class Signup(UserCreationForm):
    password2 = forms.CharField(label='Confirm passwors(again)',widget = forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username','first_name','last_name','email']
        labels = {'email':'Email'}

class EditUserProfileForm(UserChangeForm):
    password=None
    class Meta:
        model = User
        fields = ['username','first_name','last_name','email','date_joined','last_login']
        label = {'email':'email'}

        
class EditAdminProfileForm(UserChangeForm):
    password=None
    class Meta:
        model = User
        # fields = ['username','first_name','last_name','email','date_joined','last_login']
        fields = '__all__'
        label = {'email':'email'}






# class Signup(forms.ModelForm):
#     class Meta:
#         model = User
#         fields = ['username','first_name','last_name','email']
#         # fields = '__all__'
