
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm

from .models import UserProfile


class RegistrationForm(UserCreationForm):

    email = forms.EmailField(required=True)

    first_name = forms.CharField(max_length=100, required=True)

    last_name = forms.CharField(max_length=100, required=True)

    phone = forms.CharField(max_length=20, required=False)

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'phone',
            'password1',
            'password2',
        ]

    def clean_email(self):
        email = self.cleaned_data['email'].lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "This email is already registered."
            )

        return email

    def save(self, commit=True):
        user = super().save(commit=False)

        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']

        if commit:
            user.save()

            UserProfile.objects.create(
                user=user,
                phone=self.cleaned_data['phone'],
                role='member'
            )

        return user


class UserUpdateForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']


class ProfileForm(forms.ModelForm):

    class Meta:
        model = UserProfile
        fields = ['phone']
