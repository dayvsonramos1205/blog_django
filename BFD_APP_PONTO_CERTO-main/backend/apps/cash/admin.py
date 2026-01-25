from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline
from unfold.decorators import display
from .models import CashRegister, CashTransaction


class CashTransactionInline(TabularInline):
    model = CashTransaction
    extra = 1
    readonly_fields = ['created_at']
    fields = ['transaction_type', 'amount', 'description', 'created_at']


@admin.register(CashRegister)
class CashRegisterAdmin(ModelAdmin):
    list_display = ['user', 'status', 'opening_balance', 'closing_balance', 'opened_at']
    search_fields = ['user__username', 'user__email']
    list_filter = ['status', 'opened_at']
    readonly_fields = ['opened_at', 'closed_at']
    inlines = [CashTransactionInline]
    fieldsets = (
        ('Informações da Caixa', {
            'fields': ('user', 'status')
        }),
        ('Saldos', {
            'fields': ('opening_balance', 'closing_balance')
        }),
        ('Datas', {
            'fields': ('opened_at', 'closed_at')
        }),
        ('Adicional', {
            'fields': ('notes',)
        }),
    )


@admin.register(CashTransaction)
class CashTransactionAdmin(ModelAdmin):
    list_display = ['register', 'transaction_type', 'amount_display', 'description', 'created_at']
    search_fields = ['register__user__username', 'description']
    list_filter = ['transaction_type', 'created_at']
    readonly_fields = ['created_at']

    @display(description='Valor')
    def amount_display(self, obj):
        return f"R$ {obj.amount:.2f}"
