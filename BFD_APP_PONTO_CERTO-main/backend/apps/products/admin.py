from django.contrib import admin
from unfold.admin import ModelAdmin
from unfold.decorators import display
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(ModelAdmin):
    list_display = ['name', 'active', 'product_count']
    search_fields = ['name']
    list_filter = ['active', 'created_at']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('name', 'description', 'active')
        }),
        ('Auditoria', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    @display(description='Produtos')
    def product_count(self, obj):
        return obj.product_set.count()


@admin.register(Product)
class ProductAdmin(ModelAdmin):
    list_display = ['sku', 'name', 'category', 'price', 'quantity', 'is_low_stock', 'profit_percentage']
    search_fields = ['sku', 'barcode', 'name']
    list_filter = ['category', 'active', 'created_at']
    readonly_fields = ['created_at', 'updated_at', 'profit', 'profit_percentage', 'is_low_stock']
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('name', 'description', 'category', 'active')
        }),
        ('Identificadores', {
            'fields': ('sku', 'barcode')
        }),
        ('Preços', {
            'fields': ('cost', 'price', 'profit', 'profit_percentage')
        }),
        ('Estoque', {
            'fields': ('quantity', 'minimum_quantity', 'is_low_stock')
        }),
        ('Auditoria', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    @display(description='Lucro %', ordering='price')
    def profit_percentage(self, obj):
        if obj.cost > 0:
            percentage = ((obj.price - obj.cost) / obj.cost) * 100
            return f"{percentage:.1f}%"
        return "N/A"
