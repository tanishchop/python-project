from django.urls import path, include
from . import views
from django.contrib.auth import views as auth_views

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register, name='register'),
    path('ngo/register/', views.ngo_register, name='ngo_register'),
    path('profile/', views.profile, name='profile'),
]