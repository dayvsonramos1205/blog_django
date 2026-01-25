from django.contrib import admin
from unfold.admin import ModelAdmin
from unfold.decorators import display
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(ModelAdmin):
    list_display = ['name', 'document', 'email', 'phone', 'active']
    search_fields = ['name', 'document', 'email']
    list_filter = ['active', 'created_at']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Informações Pessoais', {
            'fields': ('name', 'email', 'phone', 'document')
        }),
        ('Endereço', {
            'fields': ('address',),
            'classes': ('collapse',)
        }),
        ('Status', {
            'fields': ('active',)
        }),
        ('Auditoria', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
