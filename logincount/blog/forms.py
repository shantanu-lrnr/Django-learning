from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm,UsernameField
from django import forms

from .models import Post
from django.utils.translation import gettext,gettext_lazy as _


class SignupForm(UserCreationForm):
    password1 =forms.CharField(label='Password',widget=forms.PasswordInput(attrs={'class':'form-control mt-2'}))
    password2 =forms.CharField(label='Confirm Password(again)',widget=forms.PasswordInput(attrs={'class':'form-control mt-2'}))
    
    class Meta:
        model = User
        fields = ['username','first_name','last_name','email']
        labels = {'first_name': 'First Name',
                  'last_name':'Last Name',
                  'email':'Email'
                  }
        widgets ={ 'username': forms.TextInput(attrs={'class': "form-control mt-2"}),
                  'first_name': forms.TextInput(attrs={'class': "form-control mt-2"}),
                  'last_name': forms.TextInput(attrs={'class': "form-control mt-2"}),
                  'email': forms.EmailInput(attrs={'class': "form-control mt-2"}),

        }

class LoginForm(AuthenticationForm):
    username = UsernameField(widget=forms.TextInput(attrs={"autofocus": True,'class':'form-control mt-2'}))
    password = forms.CharField(
        label=_("Password"),
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "current-password",'class':'form-control mt-2'}),
    )

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = '__all__'
        labels = {'desc':'Description'}
        widgets = {'title': forms.TextInput(attrs={'class':'form-control mt-2'}),
                  'desc': forms.Textarea(attrs={'class':'form-control mt-2'})
                  }

