from django.contrib import admin
from django.urls import path, include
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('BACKEND.WebApplication.urls')),
    path('accounts/', include('BACKEND.Accounts.urls')),
]