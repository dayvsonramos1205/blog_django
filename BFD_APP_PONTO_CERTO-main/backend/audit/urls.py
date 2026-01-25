from django.urls import path
from . import views

app_name = 'backend.audit'

urlpatterns = [
    path('', views.audit_log, name='audit_log'),
]
