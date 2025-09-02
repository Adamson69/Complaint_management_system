from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class StudentRegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','email','password1','password2']
    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'student'
        if commit: user.save()
        return user

class StaffRegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','email','password1','password2']
    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'staff'
        if commit: user.save()
        return user

class AdminRegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','email','password1','password2']
    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'admin'
        if commit: user.save()
        return user
