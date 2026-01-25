from django.db import models
from django.contrib.auth.models import User
import json


class AuditLog(models.Model):
    """Logs de Auditoria"""
    ACTION_TYPES = [
        ('create', 'Criação'),
        ('update', 'Atualização'),
        ('delete', 'Exclusão'),
        ('view', 'Visualização'),
        ('login', 'Login'),
        ('logout', 'Logout'),
    ]

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField('Ação', max_length=50, choices=ACTION_TYPES)
    model = models.CharField('Modelo', max_length=100)
    object_id = models.IntegerField('ID do Objeto', null=True, blank=True)
    description = models.CharField('Descrição', max_length=255)
    old_values = models.JSONField('Valores Anteriores', default=dict, blank=True)
    new_values = models.JSONField('Novos Valores', default=dict, blank=True)
    ip_address = models.GenericIPAddressField('IP', null=True, blank=True)
    created_at = models.DateTimeField('Data', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Log de Auditoria'
        verbose_name_plural = 'Logs de Auditoria'
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['user', '-created_at']),
        ]

    def __str__(self):
        return f"{self.get_action_display()} - {self.model} ({self.created_at.strftime('%d/%m/%Y %H:%M')})"
