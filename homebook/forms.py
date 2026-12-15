from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from homebook.models import User

class RegisterForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("first_name", "email")

    def save(self, commit: bool = True) -> User:
        user = super().save(commit=False)
        user.email = user.email.lower().strip()
        user.username = user.email

        if commit:
            user.save()

        return user

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["password1"].help_text = ""
        self.fields["password2"].help_text = ""


class LoginForm(AuthenticationForm):
    username = forms.EmailField(label='Email')

    def clean_username(self) -> str:
        username: str = self.cleaned_data.get("username", "")

        return username.lower().strip()