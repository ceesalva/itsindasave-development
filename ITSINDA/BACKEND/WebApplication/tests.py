from urllib.parse import urlencode

from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse


class MemberSectionNavigationTests(TestCase):

    def test_existing_pages_render_for_signed_in_member(self):
        user = User.objects.create_user(username='member', password='test-password')
        self.client.force_login(user)

        page_names = (
            'public:home',
            'public:features',
            'public:how_it_works',
            'accounts:profile',
        )
        for page_name in page_names:
            with self.subTest(page=page_name):
                response = self.client.get(reverse(page_name))
                self.assertEqual(response.status_code, 200)
                if page_name == 'accounts:profile':
                    self.assertContains(response, 'Join a group')
                    self.assertContains(response, 'Create a group')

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

    def test_group_actions_show_construction_notices(self):
        user = User.objects.create_user(username='member', password='test-password')
        self.client.force_login(user)

        for action, expected_text in (
            ('join', 'Group registration is under construction.'),
            ('create', 'Group creation is under construction.'),
        ):
            with self.subTest(action=action):
                response = self.client.get(
                    reverse('public:groups'),
                    {'action': action},
                )
                self.assertContains(response, expected_text)
