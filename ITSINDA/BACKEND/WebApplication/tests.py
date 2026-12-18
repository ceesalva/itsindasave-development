from urllib.parse import urlencode

from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse


class MemberSectionNavigationTests(TestCase):

    def test_sidebar_section_routes_require_login_and_render(self):
        user = User.objects.create_user(username='member', password='test-password')
        section_names = ('groups', 'savings', 'loans', 'transactions', 'notifications')

        for section_name in section_names:
            url = reverse(f'public:{section_name}')
            response = self.client.get(url)
            self.assertRedirects(
                response,
                f'{reverse("accounts:login")}?{urlencode({"next": url})}',
                fetch_redirect_response=False,
            )

        self.client.force_login(user)
        for section_name in section_names:
            with self.subTest(section=section_name):
                response = self.client.get(reverse(f'public:{section_name}'))
                self.assertEqual(response.status_code, 200)
