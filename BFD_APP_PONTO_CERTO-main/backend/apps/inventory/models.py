from django.db import models
from django.contrib.auth.models import User
from backend.apps.products.models import Product


class InventoryMovement(models.Model):
    """Movimento de Estoque"""
    MOVEMENT_TYPES = [
        ('purchase', 'Compra'),
        ('sale', 'Venda'),
        ('adjustment', 'Ajuste'),
        ('return', 'Devolução'),
        ('loss', 'Perda'),
    ]

    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='movements')
    movement_type = models.CharField('Tipo de Movimento', max_length=20, choices=MOVEMENT_TYPES)
    quantity = models.IntegerField('Quantidade')
    reference = models.CharField('Referência', max_length=100, blank=True)
    notes = models.TextField('Observações', blank=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField('Data', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Movimento de Estoque'
        verbose_name_plural = 'Movimentos de Estoque'

    def __str__(self):
        return f"{self.product.name} - {self.quantity} ({self.get_movement_type_display()})"
