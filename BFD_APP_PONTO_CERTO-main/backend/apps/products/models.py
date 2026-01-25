from django.db import models


class Category(models.Model):
    """Categoria de Produtos"""
    name = models.CharField('Nome', max_length=100, unique=True)
    description = models.TextField('Descrição', blank=True)
    active = models.BooleanField('Ativo', default=True)
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    updated_at = models.DateTimeField('Atualizado em', auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'

    def __str__(self):
        return self.name


class Product(models.Model):
    """Produto do Sistema"""
    name = models.CharField('Nome', max_length=200)
    description = models.TextField('Descrição', blank=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='products')
    sku = models.CharField('SKU', max_length=50, unique=True)
    barcode = models.CharField('Código de Barras', max_length=100, blank=True)
    price = models.DecimalField('Preço', max_digits=10, decimal_places=2)
    cost = models.DecimalField('Custo', max_digits=10, decimal_places=2)
    quantity = models.IntegerField('Quantidade em Estoque', default=0)
    minimum_quantity = models.IntegerField('Quantidade Mínima', default=10)
    active = models.BooleanField('Ativo', default=True)
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    updated_at = models.DateTimeField('Atualizado em', auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'
        indexes = [
            models.Index(fields=['sku']),
            models.Index(fields=['barcode']),
            models.Index(fields=['category']),
        ]

    def __str__(self):
        return f"{self.name} (SKU: {self.sku})"

    @property
    def profit(self):
        """Lucro por unidade"""
        return self.price - self.cost

    @property
    def is_low_stock(self):
        """Verifica se está com estoque baixo"""
        return self.quantity <= self.minimum_quantity
