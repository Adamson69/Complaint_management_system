from django import forms
from .models import Complaint
from django.contrib.auth.forms import UserCreationForm
from .models import User

class StudentRegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]


class StaffRegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]


class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ['title', 'description']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter complaint title'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Describe your issue in detail...',
                'rows': 5,
            }),
        }


class ComplaintAssignForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ['staff']
        widgets = {
            'staff': forms.Select(attrs={
                'class': 'form-control'
            }),
        }
