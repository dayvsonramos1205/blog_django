from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from backend.core.models import Role

User = get_user_model()

class Command(BaseCommand):
    help = 'Cria usuários padrão para diferentes perfis'

    def handle(self, *args, **options):
        users_data = [
            {
                'username': 'caixa',
                'first_name': 'Caixa',
                'email': 'caixa@pontocerto.com',
                'role_name': 'Caixa'
            },
            {
                'username': 'operador',
                'first_name': 'Operador',
                'email': 'operador@pontocerto.com',
                'role_name': 'Operador'
            },
            {
                'username': 'gerente_estoque',
                'first_name': 'Gerente',
                'last_name': 'de Estoque',
                'email': 'gerente.estoque@pontocerto.com',
                'role_name': 'Gerente de Estoque'
            },
            {
                'username': 'gerente',
                'first_name': 'Gerente',
                'email': 'gerente@pontocerto.com',
                'role_name': 'Gerente'
            },
        ]

        password = '123456'
        created_count = 0
        updated_count = 0

        self.stdout.write('\n' + '='*60)
        self.stdout.write(self.style.SUCCESS('🔐 Criando/Atualizando Usuários de Teste'))
        self.stdout.write('='*60 + '\n')

        for user_data in users_data:
            username = user_data['username']
            role_name = user_data['role_name']
            
            try:
                # Buscar ou criar role
                role, role_created = Role.objects.get_or_create(name=role_name)
                
                # Buscar ou criar usuário
                user, created = User.objects.get_or_create(
                    username=username,
                    defaults={
                        'email': user_data['email'],
                        'first_name': user_data.get('first_name', ''),
                        'last_name': user_data.get('last_name', ''),
                        'is_active': True,
                        'role': role,
                    }
                )

                # Sempre atualizar a senha e role
                user.set_password(password)
                user.role = role
                user.save()

                if created:
                    self.stdout.write(
                        self.style.SUCCESS(f'✅ Usuário criado: {username} ({role_name})')
                    )
                    created_count += 1
                else:
                    self.stdout.write(
                        self.style.WARNING(f'🔄 Usuário atualizado: {username} ({role_name})')
                    )
                    updated_count += 1

                self.stdout.write(f'   📧 Email: {user.email}')
                self.stdout.write(f'   🔑 Senha: {password}\n')

            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'❌ Erro ao criar/atualizar {username}: {str(e)}')
                )

        self.stdout.write('='*60)
        self.stdout.write(self.style.SUCCESS(f'✅ Criados: {created_count}'))
        self.stdout.write(self.style.WARNING(f'🔄 Atualizados: {updated_count}'))
        self.stdout.write('='*60 + '\n')

        self.stdout.write(self.style.SUCCESS('ℹ️  Credenciais:'))
        self.stdout.write(self.style.SUCCESS('   Usuário: caixa | Senha: 123456 | Perfil: Caixa'))
        self.stdout.write(self.style.SUCCESS('   Usuário: operador | Senha: 123456 | Perfil: Operador'))
        self.stdout.write(self.style.SUCCESS('   Usuário: gerente_estoque | Senha: 123456 | Perfil: Gerente de Estoque'))
        self.stdout.write(self.style.SUCCESS('   Usuário: gerente | Senha: 123456 | Perfil: Gerente\n'))
