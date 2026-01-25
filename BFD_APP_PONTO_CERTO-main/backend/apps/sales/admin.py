from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline
from unfold.decorators import display
from .models import Sale, SaleItem
from backend.apps.products.models import Product


class SaleItemInline(TabularInline):
    model = SaleItem
    extra = 1
    readonly_fields = ['subtotal']
    fields = ['product', 'quantity', 'unit_price', 'discount', 'subtotal']


@admin.register(Sale)
class SaleAdmin(ModelAdmin):
    list_display = ['id', 'customer', 'total_display', 'payment_method', 'status', 'created_at']
    search_fields = ['customer__name', 'id']
    list_filter = ['status', 'payment_method', 'created_at']
    readonly_fields = ['created_at', 'updated_at', 'total', 'items_count']
    inlines = [SaleItemInline]
    fieldsets = (
        ('Informações da Venda', {
            'fields': ('customer', 'user', 'status')
        }),
        ('Detalhes', {
            'fields': ('items_count', 'total', 'discount', 'payment_method')
        }),
        ('Adicional', {
            'fields': ('notes',)
        }),
        ('Auditoria', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    @display(description='Total')
    def total_display(self, obj):
        return f"R$ {obj.total:.2f}"

    @display(description='Itens')
    def items_count(self, obj):
        return obj.items.count()


@admin.register(SaleItem)
class SaleItemAdmin(ModelAdmin):
    list_display = ['sale', 'product', 'quantity', 'unit_price', 'discount', 'subtotal_display']
    search_fields = ['product__name', 'sale__id']
    list_filter = ['sale__created_at']
    readonly_fields = ['subtotal']

    @display(description='Subtotal')
    def subtotal_display(self, obj):
        return f"R$ {obj.subtotal:.2f}"
