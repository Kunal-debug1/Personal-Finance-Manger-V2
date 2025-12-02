from django.urls import path
from . import views

app_name = 'transactions'

urlpatterns = [
    path('', views.transactions_list, name='list'),   # ✅ Corrected function name
    path('add/', views.transaction_add, name='add'),
]
