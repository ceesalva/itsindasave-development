
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.utils.http import url_has_allowed_host_and_scheme

from .forms import (
    RegistrationForm,
    UserUpdateForm,
    ProfileForm
)

from .models import UserProfile


# USER REGISTRATION
def register_view(request):

    if request.user.is_authenticated:
        return redirect('accounts:profile')

    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            login(request, user)

            messages.success(
                request,
                'Your account was created successfully!'
            )

            return redirect('accounts:profile')

    else:
        form = RegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


# USER LOGIN
def login_view(request):

    if request.user.is_authenticated:
        return redirect('accounts:profile')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

            next_url = request.POST.get('next') or request.GET.get('next')

            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)

            return redirect('accounts:profile')

        messages.error(
            request,
            'Invalid username or password.'
        )

    return render(request, 'accounts/login.html')


# USER LOGOUT
@login_required
def logout_view(request):

    if request.method == 'POST':
        logout(request)
        messages.success(request, 'You have logged out.')
        return redirect('accounts:login')

    return render(request, 'accounts/logout.html')


# USER PROFILE
@login_required
def profile_view(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    return render(
        request,
        'dashboard/member_dashboard.html',
        {
            'profile': profile,
            'total_groups': 0,
            'total_savings': 0,
            'active_loans': 0,
            'pending_loans': 0,
            'recent_transactions': [],
        }
    )


# EDIT PROFILE
@login_required
def edit_profile_view(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        user_form = UserUpdateForm(
            request.POST,
            instance=request.user
        )

        profile_form = ProfileForm(
            request.POST,
            instance=profile
        )

        if user_form.is_valid() and profile_form.is_valid():

            user_form.save()
            profile_form.save()

            messages.success(
                request,
                'Profile updated successfully!'
            )

            return redirect('accounts:profile')

    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileForm(instance=profile)

    return render(
        request,
        'accounts/edit_profile.html',
        {
            'user_form': user_form,
            'profile_form': profile_form
        }
    )


# CHANGE PASSWORD
@login_required
def change_password_view(request):

    if request.method == 'POST':

        form = PasswordChangeForm(
            user=request.user,
            data=request.POST
        )

        if form.is_valid():

            user = form.save()

            update_session_auth_hash(request, user)

            messages.success(
                request,
                'Your password was changed successfully!'
            )

            return redirect('accounts:profile')

    else:
        form = PasswordChangeForm(user=request.user)

    return render(
        request,
        'accounts/password_change.html',
        {'form': form}
    )
