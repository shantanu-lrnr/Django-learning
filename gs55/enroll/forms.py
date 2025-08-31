from django import forms
from .models import User


class StudentRegistration(forms.ModelForm):
    class Meta:
        model = User
        # fields = '__all__'
        # fields = ['name','email','password']
        # exclude = ['password']
        exclude = ('password',)
