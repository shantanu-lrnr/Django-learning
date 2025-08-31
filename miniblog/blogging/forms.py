from django import forms
from django.contrib.auth.models import User 
from django.contrib.auth.forms import UserCreationForm
from .models import Blog


class Signup(UserCreationForm):
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'class5 same'}))
    password2 = forms.CharField(label="Confirm password(again)",widget=forms.PasswordInput(attrs={'class':'class6 same'}))
    class Meta:
        model = User
        fields = ['username','first_name','last_name','email']
        labels = {'email':'Email' }
        widgets = {'username':forms.TextInput(attrs={'class':'class1 same'}),
                  'first_name':forms.TextInput(attrs={'class':'class2 same'}),
                  'last_name':forms.TextInput(attrs={'class':'class3 same'}),
                  'email': forms.EmailInput(attrs={'class':'class4 same'})
                  }
        
class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = '__all__'