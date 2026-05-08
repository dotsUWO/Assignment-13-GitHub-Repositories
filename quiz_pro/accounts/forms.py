from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

#registration form
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    is_teacher = forms.BooleanField(
        required=False,
        label='I am a teacher or parent',
        widget=forms.CheckboxInput()
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'is_teacher']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.help_text = None

#login form
class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.help_text = None

#search students
class AddStudentForm(forms.Form):
    username_or_email = forms.CharField(
        max_length=254,
        label='Username or Email',
        widget=forms.TextInput(attrs={'placeholder': 'Search by username or email'})
    )