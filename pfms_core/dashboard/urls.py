from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.home_view, name='home'),  # public homepage
    path('dashboard/', views.dashboard_home, name='dashboard'),  # logged-in dashboard
]
