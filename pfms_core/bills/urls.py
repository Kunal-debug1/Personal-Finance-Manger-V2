from django.urls import path
from . import views

app_name = 'bills'

urlpatterns = [
    path('', views.bill_list, name='list'),
    path('add/', views.bill_add, name='add'),
]
