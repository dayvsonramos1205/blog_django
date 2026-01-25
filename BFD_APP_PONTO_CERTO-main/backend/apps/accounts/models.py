from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """Perfil de Usuário com Funções"""
    ROLES = [
        ('admin', 'Administrador'),
        ('manager', 'Gerente'),
        ('cashier', 'Caixa'),
        ('operator', 'Operador'),
        ('inventory_manager', 'Gerente de Estoque'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField('Função', max_length=50, choices=ROLES, default='operator')
    is_active = models.BooleanField('Ativo', default=True)
    created_at = models.DateTimeField('Data de Criação', auto_now_add=True)
    updated_at = models.DateTimeField('Última Atualização', auto_now=True)

    class Meta:
        verbose_name = 'Perfil de Usuário'
        verbose_name_plural = 'Perfis de Usuários'

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.get_role_display()}"
