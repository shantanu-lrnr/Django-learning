from .models import Student
from django import forms


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'

        widgets = {
            "name":forms.TextInput(attrs={'class':'myclass'}),
            "password":forms.PasswordInput(attrs={'class':'myclass'})
        }
        
