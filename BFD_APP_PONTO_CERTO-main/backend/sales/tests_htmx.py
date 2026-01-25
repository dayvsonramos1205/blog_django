import pytest
from django.test import Client
from django.contrib.auth.models import User
from backend.sales.models import Sale, SaleItem
from backend.products.models import Product, Category
from backend.cash.models import CashSession
import json


@pytest.fixture
def client():
    return Client()


@pytest.fixture
def user(db):
    return User.objects.create_user(
        username='testuser',
        email='test@example.com',
        password='testpass123'
    )


@pytest.fixture
def cash_session(db, user):
    return CashSession.objects.create(
        operator=user,
        status='open',
        opening_balance=100.00
    )


@pytest.fixture
def category(db):
    return Category.objects.create(
        name='Test Category',
        description='Test'
    )


@pytest.fixture
def product(db, category):
    return Product.objects.create(
        sku='TEST-001',
        barcode='1234567890',
        name='Test Product',
        description='Test Product Description',
        category=category,
        unit_cost=10.00,
        sale_price=20.00,
        minimum_stock=5,
        current_stock=100,
        is_active=True
    )


@pytest.mark.django_db
class TestPOSViews:
    """Testes para as views do PDV"""

    def test_pos_page_requires_login(self, client):
        """PDV deve requerer login"""
        response = client.get('/pos/')
        assert response.status_code == 302  # Redirect para login

    def test_pos_page_loads(self, client, user, cash_session):
        """PDV deve carregar com sucesso"""
        client.login(username='testuser', password='testpass123')
        response = client.get('/pos/')
        assert response.status_code == 200
        assert 'Carrinho de Vendas' in response.content.decode()

    def test_search_products(self, client, user, product):
        """Busca de produtos deve retornar resultados"""
        client.login(username='testuser', password='testpass123')
        response = client.get('/sales/api/search-products/?q=Test')
        assert response.status_code == 200
        assert product.name in response.content.decode()

    def test_search_products_minimum_chars(self, client, user):
        """Busca com menos de 2 caracteres deve retornar mensagem"""
        client.login(username='testuser', password='testpass123')
        response = client.get('/sales/api/search-products/?q=T')
        assert response.status_code == 200
        assert 'Digite pelo menos 2 caracteres' in response.content.decode()

    def test_add_to_cart(self, client, user, product, cash_session):
        """Adicionar produto ao carrinho"""
        client.login(username='testuser', password='testpass123')
        
        data = json.dumps({
            'product_id': product.id,
            'quantity': 2
        })
        
        response = client.post(
            '/sales/api/add-to-cart/',
            data=data,
            content_type='application/json'
        )
        
        assert response.status_code == 200
        
        # Verificar se o item foi adicionado
        sale = Sale.objects.filter(operator=user, status='pending').first()
        assert sale is not None
        assert sale.items.count() == 1
        assert sale.items.first().quantity == 2

    def test_remove_from_cart(self, client, user, product):
        """Remover produto do carrinho"""
        client.login(username='testuser', password='testpass123')
        
        # Criar venda e item
        sale = Sale.objects.create(
            operator=user,
            status='pending',
            sale_number='TEST-001'
        )
        
        sale_item = SaleItem.objects.create(
            sale=sale,
            product=product,
            quantity=1,
            unit_price=product.sale_price,
            total=product.sale_price
        )
        
        data = json.dumps({
            'item_id': sale_item.id
        })
        
        response = client.post(
            '/sales/api/remove-from-cart/',
            data=data,
            content_type='application/json'
        )
        
        assert response.status_code == 200
        assert SaleItem.objects.filter(id=sale_item.id).count() == 0

    def test_update_quantity(self, client, user, product):
        """Atualizar quantidade do item"""
        client.login(username='testuser', password='testpass123')
        
        # Criar venda e item
        sale = Sale.objects.create(
            operator=user,
            status='pending',
            sale_number='TEST-002'
        )
        
        sale_item = SaleItem.objects.create(
            sale=sale,
            product=product,
            quantity=1,
            unit_price=product.sale_price,
            total=product.sale_price
        )
        
        data = json.dumps({
            'item_id': sale_item.id,
            'quantity': 5
        })
        
        response = client.post(
            '/sales/api/update-quantity/',
            data=data,
            content_type='application/json'
        )
        
        assert response.status_code == 200
        
        # Verificar quantidade atualizada
        sale_item.refresh_from_db()
        assert sale_item.quantity == 5

    def test_apply_discount(self, client, user, product):
        """Aplicar desconto à venda"""
        client.login(username='testuser', password='testpass123')
        
        # Criar venda com item
        sale = Sale.objects.create(
            operator=user,
            status='pending',
            sale_number='TEST-003',
            subtotal=100.00
        )
        
        data = json.dumps({
            'discount': 10  # 10%
        })
        
        response = client.post(
            '/sales/api/apply-discount/',
            data=data,
            content_type='application/json'
        )
        
        assert response.status_code == 200
        
        # Verificar desconto aplicado
        sale.refresh_from_db()
        assert sale.discount_percentage == 10

    def test_checkout(self, client, user, product):
        """Finalizar venda"""
        client.login(username='testuser', password='testpass123')
        
        # Criar venda com item
        sale = Sale.objects.create(
            operator=user,
            status='pending',
            sale_number='TEST-004',
            subtotal=20.00,
            total=20.00
        )
        
        SaleItem.objects.create(
            sale=sale,
            product=product,
            quantity=1,
            unit_price=product.sale_price,
            total=product.sale_price
        )
        
        data = json.dumps({
            'payment_method': 'cash'
        })
        
        response = client.post(
            '/sales/api/checkout/',
            data=data,
            content_type='application/json'
        )
        
        assert response.status_code == 200
        assert 'Comprovante' in response.content.decode()
        
        # Verificar venda marcada como completa
        sale.refresh_from_db()
        assert sale.status == 'completed'

    def test_cancel_sale(self, client, user, product):
        """Cancelar venda pendente"""
        client.login(username='testuser', password='testpass123')
        
        # Criar venda
        sale = Sale.objects.create(
            operator=user,
            status='pending',
            sale_number='TEST-005'
        )
        
        response = client.post('/sales/api/cancel-sale/')
        
        assert response.status_code == 200
        assert Sale.objects.filter(id=sale.id).count() == 0
