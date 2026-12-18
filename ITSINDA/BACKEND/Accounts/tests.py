
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from .models import UserProfile
from .forms import RegistrationForm


class AccountTests(TestCase):

    def test_registration_creates_user_and_profile(self):

        form_data = {
            'username': 'testuser',
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'test@example.com',
            'phone': '0780000000',
            'password1': 'StrongTestPassword123!',
            'password2': 'StrongTestPassword123!',
        }

        form = RegistrationForm(data=form_data)

        self.assertTrue(form.is_valid(), form.errors)

        user = form.save()

        self.assertTrue(
            User.objects.filter(username='testuser').exists()
        )

        self.assertTrue(
            UserProfile.objects.filter(user=user).exists()
        )

    def test_user_profile_default_role(self):

        user = User.objects.create_user(
            username='member1',
            password='TestPassword123!'
        )

        profile = UserProfile.objects.create(user=user)

        self.assertEqual(profile.role, 'member')

    def test_signing_out_redirects_to_login(self):
        user = User.objects.create_user(
            username='member',
            password='TestPassword123!'
        )
        self.client.force_login(user)

        response = self.client.post(reverse('accounts:logout'))

        self.assertRedirects(
            response,
            reverse('accounts:login'),
            fetch_redirect_response=False,
        )
        self.assertNotIn('_auth_user_id', self.client.session)
