from django import forms
from .models import User

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['name','email','phone','countryOption','cityOption','company', 'position', 'join', 'status', 'image']

class UserEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['name','countryOption','cityOption','company', 'position', 'join', 'status', 'image']