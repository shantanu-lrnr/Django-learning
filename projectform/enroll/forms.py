from django import forms
from .models import User

class Registration(forms.ModelForm):
    class Meta:
        model = User
        fields = '__all__'  #This takes all fields of model class

        # using labels here for better readability in the form
        labels = {
                 'name':'Full Name',
                  'email':'Email',
                  'phone':'Phone Number',
                  'country':'Country',
                  'state':'State',
                  'zip_code':'Zip Code',
                  'profile_picture':'Profile Picture'
                  }  
        error_messages = {'email':{'invalid':'enter valid one'}}