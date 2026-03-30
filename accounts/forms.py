from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Profile

class RegisterForm(UserCreationForm):
    email = forms.EmailField()
    
    
    class Meta:
        model = User
        fields = ["username","email","password1","password2",]
        widgets = {
            "id": forms.TextInput(attrs={"readonly":"readonly"}),
            "date_joined": forms.TextInput(attrs={"readonly":"readonly"})
        }

        
class LoginForm(AuthenticationForm):
    pass

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["bio"]