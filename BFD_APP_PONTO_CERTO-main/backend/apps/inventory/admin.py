from django.contrib import admin
from unfold.admin import ModelAdmin
from unfold.decorators import display
from .models import InventoryMovement


@admin.register(InventoryMovement)
class InventoryMovementAdmin(ModelAdmin):
    list_display = ['product', 'movement_type', 'quantity', 'user', 'created_at']
    search_fields = ['product__name', 'product__sku', 'reference']
    list_filter = ['movement_type', 'created_at']
    readonly_fields = ['created_at']
    fieldsets = (
        ('Movimento', {
            'fields': ('product', 'movement_type', 'quantity')
        }),
        ('Detalhes', {
            'fields': ('reference', 'notes')
        }),
        ('Auditoria', {
            'fields': ('user', 'created_at')
        }),
    )

    def save_model(self, request, obj, form, change):
        if not obj.user:
            obj.user = request.user
        super().save_model(request, obj, form, change)
