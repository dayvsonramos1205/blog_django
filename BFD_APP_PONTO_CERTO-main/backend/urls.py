from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.welcome, name='home'),
    path('admin/', admin.site.urls),
    path('__debug__/', include('debug_toolbar.urls')),
]
