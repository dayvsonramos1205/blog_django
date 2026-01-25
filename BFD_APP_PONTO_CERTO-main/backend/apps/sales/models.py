from django.db import models
from django.contrib.auth.models import User
from backend.apps.products.models import Product
from backend.apps.customers.models import Customer


class Sale(models.Model):
    """Venda"""
    PAYMENT_CHOICES = [
        ('cash', 'Dinheiro'),
        ('card', 'Cartão'),
        ('check', 'Cheque'),
        ('pix', 'PIX'),
        ('credit', 'Crédito'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pendente'),
        ('completed', 'Concluída'),
        ('cancelled', 'Cancelada'),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True, related_name='sales')
    user = models.ForeignKey(User, on_delete=models.PROTECT, related_name='sales')
    total = models.DecimalField('Total', max_digits=10, decimal_places=2)
    discount = models.DecimalField('Desconto', max_digits=10, decimal_places=2, default=0)
    payment_method = models.CharField('Forma de Pagamento', max_length=20, choices=PAYMENT_CHOICES)
    status = models.CharField('Status', max_length=20, choices=STATUS_CHOICES, default='completed')
    notes = models.TextField('Observações', blank=True)
    created_at = models.DateTimeField('Data da Venda', auto_now_add=True)
    updated_at = models.DateTimeField('Atualizado em', auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Venda'
        verbose_name_plural = 'Vendas'
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['status']),
        ]

    def __str__(self):
        return f"Venda #{self.id} - R$ {self.total}"


class SaleItem(models.Model):
    """Item da Venda"""
    sale = models.ForeignKey(Sale, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.IntegerField('Quantidade')
    unit_price = models.DecimalField('Preço Unitário', max_digits=10, decimal_places=2)
    discount = models.DecimalField('Desconto', max_digits=10, decimal_places=2, default=0)
    subtotal = models.DecimalField('Subtotal', max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = 'Item da Venda'
        verbose_name_plural = 'Itens da Venda'

    def __str__(self):
        return f"{self.product.name} x{self.quantity}"
