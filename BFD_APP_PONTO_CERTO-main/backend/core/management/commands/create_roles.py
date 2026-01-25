from django.core.management.base import BaseCommand
from backend.core.models import Role

class Command(BaseCommand):
    help = 'Criar perfis padrão (roles) do sistema'

    def handle(self, *args, **options):
        roles_data = [
            {
                'name': 'Operador',
                'description': 'Operador de caixa - Realiza vendas no PDV'
            },
            {
                'name': 'Gerente',
                'description': 'Gerente - Acesso a relatórios e dashboard gerencial'
            },
            {
                'name': 'Gerente de Estoque',
                'description': 'Gerente de Estoque - Controla movimentação de produtos'
            },
            {
                'name': 'Caixa',
                'description': 'Operador de Caixa - Acesso ao PDV'
            },
        ]
        
        for role_data in roles_data:
            role, created = Role.objects.get_or_create(
                name=role_data['name'],
                defaults={'description': role_data['description']}
            )
            
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'✅ Perfil "{role.name}" criado com sucesso!')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'⚠️  Perfil "{role.name}" já existe')
                )
        
        self.stdout.write(self.style.SUCCESS('\n✅ Todos os perfis foram configurados!'))
