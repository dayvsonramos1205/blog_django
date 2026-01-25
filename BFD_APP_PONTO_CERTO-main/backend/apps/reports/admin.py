from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Report


@admin.register(Report)
class ReportAdmin(ModelAdmin):
    list_display = ['name', 'report_type', 'created_by', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['report_type', 'created_at']
    readonly_fields = ['created_by', 'created_at', 'updated_at']
    fieldsets = (
        ('Informações do Relatório', {
            'fields': ('name', 'report_type', 'description')
        }),
        ('Auditoria', {
            'fields': ('created_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def save_model(self, request, obj, form, change):
        if not obj.created_by:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)
