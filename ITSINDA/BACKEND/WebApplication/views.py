from django.shortcuts import render
from django.contrib.auth.decorators import login_required


def home_view(request):
    return render(request, 'public/home.html')

def about_view(request):
    return render(request, 'public/about.html')

def features_view(request):
    return render(request, 'public/features.html')

def how_it_works_view(request):
    return render(request, 'public/how_it_works.html')

def contact_view(request):
    return render(request, 'public/contact.html')


@login_required
def member_section_view(request, section):
    section_details = {
        'groups': ('My groups', 'Group features are not set up yet.'),
        'savings': ('My savings', 'Savings features are not set up yet.'),
        'loans': ('Loans', 'Loan features are not set up yet.'),
        'transactions': ('Transactions', 'Transaction features are not set up yet.'),
        'notifications': ('Notifications', 'Notification features are not set up yet.'),
    }
    title, message = section_details[section]

    if section == 'groups':
        action = request.GET.get('action')
        if action == 'create':
            title = 'Create a group'
            message = 'Group creation is under construction. Please check back soon.'
        elif action == 'join':
            title = 'Join a group'
            message = 'Group registration is under construction. Please check back soon.'

    return render(
        request,
        'dashboard/member_section.html',
        {'section_title': title, 'section_message': message},
    )