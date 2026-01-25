from django.contrib import admin
from unfold.admin import ModelAdmin
from unfold.decorators import display
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(ModelAdmin):
    list_display = ['user', 'role', 'is_active', 'created_at']
    search_fields = ['user__username', 'user__email', 'user__first_name']
    list_filter = ['role', 'is_active', 'created_at']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Usuário', {
            'fields': ('user',)
        }),
        ('Função e Permissões', {
            'fields': ('role', 'is_active')
        }),
        ('Auditoria', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
