from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from backend.products.models import Product
from backend.inventory.models import StockMovement
import random

User = get_user_model()

class Command(BaseCommand):
    help = 'Adiciona estoque inicial aos produtos'

    def handle(self, *args, **options):
        # Obter usuário admin
        admin_user = User.objects.filter(is_superuser=True).first()
        
        if not admin_user:
            self.stdout.write(self.style.ERROR('❌ Nenhum usuário admin encontrado!'))
            return
        
        # Listar produtos sem estoque
        products_without_stock = Product.objects.filter(current_stock=0)
        
        self.stdout.write(f'📦 Adicionando estoque a {products_without_stock.count()} produtos...')
        
        updated_count = 0
        for product in products_without_stock:
            try:
                # Gerar quantidade aleatória entre 10 e 100
                quantity = random.randint(10, 100)
                
                # Atualizar estoque do produto
                product.current_stock = quantity
                product.save()
                
                # Registrar movimentação de entrada
                StockMovement.objects.create(
                    product=product,
                    movement_type='in',
                    quantity=quantity,
                    unit_cost=product.unit_cost,
                    user=admin_user,
                    reason='Estoque inicial carregado'
                )
                
                updated_count += 1
                self.stdout.write(self.style.SUCCESS(f'✅ {product.sku}: {product.name} - {quantity} un'))
                
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'❌ Erro ao processar {product.sku}: {str(e)}'))
        
        self.stdout.write(self.style.SUCCESS(f'\n✅ Estoque adicionado a {updated_count} produtos!'))
