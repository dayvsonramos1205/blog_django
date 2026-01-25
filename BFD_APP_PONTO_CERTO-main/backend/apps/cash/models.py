from django.db import models
from django.contrib.auth.models import User
from decimal import Decimal


class CashRegister(models.Model):
    """Caixa/Registro de Caixa"""
    STATUS_CHOICES = [
        ('open', 'Aberto'),
        ('closed', 'Fechado'),
    ]

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    status = models.CharField('Status', max_length=20, choices=STATUS_CHOICES, default='closed')
    opening_balance = models.DecimalField('Saldo de Abertura', max_digits=12, decimal_places=2, default=Decimal('0'))
    closing_balance = models.DecimalField('Saldo de Fechamento', max_digits=12, decimal_places=2, null=True, blank=True)
    opened_at = models.DateTimeField('Data de Abertura', auto_now_add=True)
    closed_at = models.DateTimeField('Data de Fechamento', null=True, blank=True)
    notes = models.TextField('Observações', blank=True)

    class Meta:
        ordering = ['-opened_at']
        verbose_name = 'Caixa'
        verbose_name_plural = 'Caixas'

    def __str__(self):
        return f"Caixa {self.user.get_full_name()} - {self.opened_at.strftime('%d/%m/%Y %H:%M')}"


class CashTransaction(models.Model):
    """Transação de Caixa"""
    TRANSACTION_TYPES = [
        ('income', 'Entrada'),
        ('expense', 'Saída'),
        ('sale', 'Venda'),
    ]

    register = models.ForeignKey(CashRegister, on_delete=models.CASCADE, related_name='transactions')
    transaction_type = models.CharField('Tipo', max_length=20, choices=TRANSACTION_TYPES)
    amount = models.DecimalField('Valor', max_digits=12, decimal_places=2)
    description = models.CharField('Descrição', max_length=255)
    created_at = models.DateTimeField('Data', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Transação de Caixa'
        verbose_name_plural = 'Transações de Caixa'

    def __str__(self):
        return f"{self.get_transaction_type_display()} - R$ {self.amount}"
