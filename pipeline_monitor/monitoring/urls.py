from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),          # homepage
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add/', views.add_data, name='add_data'),
    path('clear/', views.clear_data, name='clear_data'),
]