from django.urls import path
from . import views

app_name = 'backend.customers'

urlpatterns = [
    path('', views.customer_list, name='list'),
]
