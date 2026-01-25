from django.db import models
from django.contrib.auth.models import User


class Report(models.Model):
    """Relatórios"""
    REPORT_TYPES = [
        ('sales', 'Vendas'),
        ('inventory', 'Estoque'),
        ('financial', 'Financeiro'),
        ('customers', 'Clientes'),
    ]

    name = models.CharField('Nome', max_length=255)
    report_type = models.CharField('Tipo', max_length=50, choices=REPORT_TYPES)
    description = models.TextField('Descrição', blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField('Data de Criação', auto_now_add=True)
    updated_at = models.DateTimeField('Última Atualização', auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Relatório'
        verbose_name_plural = 'Relatórios'

    def __str__(self):
        return self.name
