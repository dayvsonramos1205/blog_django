from django.db import models


class Customer(models.Model):
    """Cliente"""
    name = models.CharField('Nome', max_length=200)
    email = models.EmailField('Email', blank=True)
    phone = models.CharField('Telefone', max_length=20, blank=True)
    document = models.CharField('CPF/CNPJ', max_length=20, unique=True, blank=True)
    address = models.TextField('Endereço', blank=True)
    active = models.BooleanField('Ativo', default=True)
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    updated_at = models.DateTimeField('Atualizado em', auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'
        indexes = [
            models.Index(fields=['name']),
            models.Index(fields=['document']),
        ]

    def __str__(self):
        return self.name
