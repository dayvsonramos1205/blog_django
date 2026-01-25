"""
Comando para resetar senha do admin
Uso: python manage.py reset_admin_password
"""

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.conf import settings

User = get_user_model()

class Command(BaseCommand):
    help = 'Reseta a senha do usuário admin para 123456'

    def handle(self, *args, **options):
        try:
            # Tentar obter o usuário admin
            admin_user = User.objects.get(username='admin')
            
            # Alterar a senha
            admin_user.set_password('123456')
            admin_user.is_active = True  # Garantir que está ativo
            admin_user.is_superuser = True
            admin_user.is_staff = True
            admin_user.save()
            
            self.stdout.write(
                self.style.SUCCESS(
                    '✅ Senha do usuário admin resetada com sucesso!\n'
                    '   Usuário: admin\n'
                    '   Senha: 123456\n'
                    f'   Modelo: {User.__name__}'
                )
            )
        except User.DoesNotExist:
            self.stdout.write(
                self.style.ERROR(
                    '❌ Usuário admin não encontrado. Criando novo...'
                )
            )
            
            try:
                # Criar novo admin
                admin_user = User.objects.create_superuser(
                    username='admin',
                    email='admin@pontocerto.com',
                    password='123456'
                )
                
                self.stdout.write(
                    self.style.SUCCESS(
                        '✅ Novo usuário admin criado!\n'
                        '   Usuário: admin\n'
                        '   Senha: 123456\n'
                        '   Email: admin@pontocerto.com\n'
                        f'   Modelo: {User.__name__}'
                    )
                )
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'❌ Erro ao criar admin: {e}')
                )

