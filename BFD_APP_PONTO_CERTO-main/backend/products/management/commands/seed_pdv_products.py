"""
Comando para criar dados de teste para o PDV

Uso:
    python manage.py seed_pdv_products
"""

from django.core.management.base import BaseCommand
from backend.products.models import Category, Product


class Command(BaseCommand):
    help = 'Cria categorias e produtos de teste para o PDV'

    def handle(self, *args, **options):
        # Criar categorias
        categories = [
            {'name': 'Bebidas', 'description': 'Bebidas em geral'},
            {'name': 'Alimentos', 'description': 'Alimentos diversos'},
            {'name': 'Higiene', 'description': 'Produtos de higiene'},
            {'name': 'Eletrônicos', 'description': 'Produtos eletrônicos'},
        ]

        created_categories = {}
        for cat in categories:
            obj, created = Category.objects.get_or_create(
                name=cat['name'],
                defaults={'description': cat['description']}
            )
            created_categories[cat['name']] = obj
            status = 'Criada' if created else 'Já existe'
            self.stdout.write(
                self.style.SUCCESS(f"Categoria '{cat['name']}' - {status}")
            )

        # Criar produtos
        products = [
            {
                'sku': 'BEV-001',
                'barcode': '1234567890001',
                'name': 'Refrigerante 2L',
                'description': 'Refrigerante sabor cola 2 litros',
                'category': 'Bebidas',
                'unit_cost': 3.50,
                'sale_price': 7.99,
                'minimum_stock': 10,
                'current_stock': 50,
            },
            {
                'sku': 'BEV-002',
                'barcode': '1234567890002',
                'name': 'Suco Natural 1L',
                'description': 'Suco natural de laranja 1 litro',
                'category': 'Bebidas',
                'unit_cost': 2.00,
                'sale_price': 5.99,
                'minimum_stock': 5,
                'current_stock': 30,
            },
            {
                'sku': 'ALI-001',
                'barcode': '1234567890003',
                'name': 'Pão Francês 500g',
                'description': 'Pão francês fresco',
                'category': 'Alimentos',
                'unit_cost': 1.50,
                'sale_price': 3.99,
                'minimum_stock': 20,
                'current_stock': 100,
            },
            {
                'sku': 'ALI-002',
                'barcode': '1234567890004',
                'name': 'Leite Integral 1L',
                'description': 'Leite integral 1 litro',
                'category': 'Alimentos',
                'unit_cost': 2.50,
                'sale_price': 4.99,
                'minimum_stock': 15,
                'current_stock': 60,
            },
            {
                'sku': 'HIG-001',
                'barcode': '1234567890005',
                'name': 'Sabonete Líquido 250ml',
                'description': 'Sabonete líquido neutro',
                'category': 'Higiene',
                'unit_cost': 1.20,
                'sale_price': 3.49,
                'minimum_stock': 10,
                'current_stock': 40,
            },
            {
                'sku': 'HIG-002',
                'barcode': '1234567890006',
                'name': 'Detergente 500ml',
                'description': 'Detergente neutro concentrado',
                'category': 'Higiene',
                'unit_cost': 0.80,
                'sale_price': 2.49,
                'minimum_stock': 20,
                'current_stock': 80,
            },
            {
                'sku': 'ELE-001',
                'barcode': '1234567890007',
                'name': 'Fone de Ouvido Bluetooth',
                'description': 'Fone de ouvido sem fio com Bluetooth',
                'category': 'Eletrônicos',
                'unit_cost': 25.00,
                'sale_price': 59.99,
                'minimum_stock': 5,
                'current_stock': 15,
            },
            {
                'sku': 'ELE-002',
                'barcode': '1234567890008',
                'name': 'Cabo USB-C 1m',
                'description': 'Cabo USB tipo C 1 metro',
                'category': 'Eletrônicos',
                'unit_cost': 3.00,
                'sale_price': 9.99,
                'minimum_stock': 20,
                'current_stock': 100,
            },
        ]

        for prod in products:
            category = created_categories.get(prod.pop('category'))
            if not category:
                continue

            obj, created = Product.objects.get_or_create(
                sku=prod['sku'],
                defaults={**prod, 'category': category}
            )
            status = 'Criado' if created else 'Já existe'
            self.stdout.write(
                self.style.SUCCESS(f"Produto '{prod['name']}' - {status}")
            )

        self.stdout.write(
            self.style.SUCCESS('✓ Dados de teste carregados com sucesso!')
        )
