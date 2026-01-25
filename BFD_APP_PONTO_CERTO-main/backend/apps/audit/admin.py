from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import AuditLog


@admin.register(AuditLog)
class AuditLogAdmin(ModelAdmin):
    list_display = ['user', 'action', 'model', 'description', 'created_at']
    search_fields = ['user__username', 'description', 'model']
    list_filter = ['action', 'model', 'created_at']
    readonly_fields = ['user', 'action', 'model', 'object_id', 'description', 'old_values', 'new_values', 'ip_address', 'created_at']
    fieldsets = (
        ('Informações da Auditoria', {
            'fields': ('user', 'action', 'model', 'object_id')
        }),
        ('Descrição', {
            'fields': ('description', 'ip_address')
        }),
        ('Valores', {
            'fields': ('old_values', 'new_values'),
            'classes': ('collapse',)
        }),
        ('Data', {
            'fields': ('created_at',)
        }),
    )

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def has_change_permission(self, request, obj=None):
        return False
