from django.core.management.base import BaseCommand
from backend.sales.models import Sale
from backend.products.models import Product
from django.contrib.auth import get_user_model

User = get_user_model()

class Command(BaseCommand):
    help = 'Verifica e testa a conexão com PDV'

    def handle(self, *args, **options):
        self.stdout.write('\n🔍 Verificando Sistema de PDV...\n')
        
        # 1. Verificar usuários
        try:
            users = User.objects.all()
            self.stdout.write(f'✅ Usuários: {users.count()} encontrados')
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'❌ Erro ao listar usuários: {e}'))
        
        # 2. Verificar produtos
        try:
            products = Product.objects.filter(is_active=True).count()
            self.stdout.write(f'✅ Produtos: {products} ativos')
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'❌ Erro ao listar produtos: {e}'))
        
        # 3. Verificar vendas
        try:
            sales = Sale.objects.all().count()
            self.stdout.write(f'✅ Vendas: {sales} no sistema')
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'❌ Erro ao listar vendas: {e}'))
        
        # 4. Tentar criar uma venda de teste
        try:
            user = User.objects.first()
            if user:
                sale, created = Sale.objects.get_or_create(
                    operator=user,
                    status='pending',
                    defaults={'sale_number': 'TEST-001', 'subtotal': 0, 'total': 0}
                )
                if created:
                    self.stdout.write(self.style.SUCCESS(f'✅ Venda de teste criada: {sale.id}'))
                else:
                    self.stdout.write(self.style.WARNING(f'⚠️  Venda de teste já existe: {sale.id}'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'❌ Erro ao criar venda de teste: {e}'))
        
        self.stdout.write('\n✅ Verificação completa!\n')
