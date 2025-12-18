name='home'
name='product'
name='profile'
name='login'

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('product/', views.product, name='product'),
    path('profile/', views.profile, name='profile'),
    path('login/', views.user_login, name='login'),
]