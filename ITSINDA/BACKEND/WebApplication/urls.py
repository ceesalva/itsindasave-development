from django.urls import path
from . import views

app_name = 'public'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    path('features/', views.features_view, name='features'),
    path('how-it-works/', views.how_it_works_view, name='how_it_works'),
    path('contact/', views.contact_view, name='contact'),
    path('groups/', views.member_section_view, {'section': 'groups'}, name='groups'),
    path('savings/', views.member_section_view, {'section': 'savings'}, name='savings'),
    path('loans/', views.member_section_view, {'section': 'loans'}, name='loans'),
    path('transactions/', views.member_section_view, {'section': 'transactions'}, name='transactions'),
    path('notifications/', views.member_section_view, {'section': 'notifications'}, name='notifications'),
]