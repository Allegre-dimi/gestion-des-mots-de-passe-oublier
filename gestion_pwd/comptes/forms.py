from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User



class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'form-control w-100',
        'placeholder': 'Entrez votre email'
    }))

    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control w-100',
        'placeholder': 'Entrez votre nom d’utilisateur'
    }))

    password1 = forms.CharField(label='Mot de passe', widget=forms.PasswordInput(attrs={
        'class': 'form-control w-100',
        'placeholder': 'Mot de passe'
    }))

    password2 = forms.CharField(label='Confirmer le mot de passe', widget=forms.PasswordInput(attrs={
        'class': 'form-control w-100',
        'placeholder': 'Confirmez le mot de passe'
    }))

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class CustomLoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Nom d’utilisateur",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Entrez votre nom d’utilisateur"
        })
    )
    password = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Entrez votre mot de passe"
        })
    )
