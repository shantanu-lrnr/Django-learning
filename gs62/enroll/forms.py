from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django import forms


class Signup(UserCreationForm):
    password2 = forms.CharField(label='Confirm passwors(again)',widget = forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username','first_name','last_name','email','is_superuser','is_staff']
        labels = {'email':'Email'}






# class Signup(forms.ModelForm):
#     class Meta:
#         model = User
#         fields = ['username','first_name','last_name','email']
#         # fields = '__all__'
