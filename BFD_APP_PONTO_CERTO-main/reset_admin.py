#!/usr/bin/env python
"""
Script para resetar/criar usuário admin com senha 123456
Executar: python manage.py shell < reset_admin.py
"""

from django.contrib.auth.models import User
from django.db import IntegrityError

# Tentar deletar o admin anterior se existir
try:
    admin_user = User.objects.get(username='admin')
    print(f"❌ Deletando usuário admin anterior...")
    admin_user.delete()
except User.DoesNotExist:
    print("ℹ️  Usuário admin não encontrado, criando novo...")

# Criar novo usuário admin
try:
    admin_user = User.objects.create_superuser(
        username='admin',
        email='admin@pontocerto.com',
        password='123456'
    )
    print(f"✅ Usuário admin criado com sucesso!")
    print(f"   Usuário: admin")
    print(f"   Senha: 123456")
    print(f"   Email: admin@pontocerto.com")
    print(f"   Permissões: Superusuário (admin completo)")
except IntegrityError as e:
    print(f"⚠️  Erro ao criar usuário: {e}")
except Exception as e:
    print(f"❌ Erro inesperado: {e}")
