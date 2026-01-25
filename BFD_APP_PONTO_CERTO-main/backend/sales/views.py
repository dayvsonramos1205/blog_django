from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_http_methods
from django.db.models import Q
from django.template.loader import render_to_string
from decimal import Decimal
from .models import Sale, SaleItem, Payment
from backend.products.models import Product
from backend.cash.models import CashSession
from django.utils import timezone
import json

@login_required(login_url='login')
def pos(request):
    """Página principal do PDV"""
    from django.contrib import messages
    import uuid
    
    try:
        # Verificar se há uma sessão de caixa aberta para o usuário
        cash_session = None
        try:
            cash_session = CashSession.objects.filter(operator=request.user, status='open').last()
        except:
            # Se CashSession não existir ou houver erro, continua sem ela
            pass
        
        # Obter ou criar uma venda pendente para esta sessão
        # Usar UUID curto para garantir que seja menor que 20 caracteres
        sale_number = f'PDV-{str(uuid.uuid4())[:8].upper()}'
        sale, created = Sale.objects.get_or_create(
            operator=request.user,
            status='pending',
            defaults={
                'sale_number': sale_number,
                'subtotal': 0,
                'total': 0,
            }
        )
        
        # Obter produtos em estoque (ordenado por nome)
        products = Product.objects.filter(
            is_active=True,
            current_stock__gt=0
        ).order_by('name')[:30]  # Limitar a 30 produtos para não sobrecarregar
        
        context = {
            'cash_session': cash_session,
            'sale': sale,
            'products': products,
        }
        return render(request, 'sales/pos.html', context)
    except Exception as e:
        # Log do erro para debug
        import traceback
        error_msg = str(e)
        print(f"Erro ao carregar PDV: {error_msg}")
        print(traceback.format_exc())
        # Mostrar mensagem de erro e redirecionar para dashboard
        messages.error(request, f'Erro ao carregar PDV: {error_msg}')
        return redirect('home')

@login_required
@require_http_methods(["GET"])
def search_products(request):
    """Buscar produtos por código, SKU ou nome - Retorna HTML via HTMX"""
    query = request.GET.get('q', '').strip()
    
    if len(query) < 2:
        return HttpResponse('<div class="alert alert-info">Digite pelo menos 2 caracteres</div>')
    
    products = Product.objects.filter(
        Q(name__icontains=query) |
        Q(sku__icontains=query) |
        Q(barcode__icontains=query),
        is_active=True,
        current_stock__gt=0
    )[:10]
    
    html = render_to_string('sales/product_list.html', {'products': products})
    return HttpResponse(html)

@login_required
@require_http_methods(["POST"])
def add_to_cart(request):
    """Adicionar item ao carrinho (PDV)"""
    try:
        data = json.loads(request.body)
        product_id = data.get('product_id')
        quantity = int(data.get('quantity', 1))
        
        product = get_object_or_404(Product, id=product_id, is_active=True)
        
        # Obter venda pendente
        sale = Sale.objects.filter(operator=request.user, status='pending').first()
        if not sale:
            import uuid
            sale = Sale.objects.create(
                operator=request.user,
                status='pending',
                sale_number=f'PDV-{str(uuid.uuid4())[:8].upper()}'
            )
        
        # Verificar se o produto já está no carrinho
        sale_item = SaleItem.objects.filter(sale=sale, product=product).first()
        
        if sale_item:
            sale_item.quantity += quantity
        else:
            sale_item = SaleItem(
                sale=sale,
                product=product,
                quantity=quantity,
                unit_price=product.sale_price
            )
        
        sale_item.save()
        
        # Atualizar totais da venda
        update_sale_totals(sale)
        
        # Renderizar o carrinho atualizado
        html = render_to_string('sales/cart_items.html', {'sale': sale})
        return HttpResponse(html)
        
    except Exception as e:
        return HttpResponse(f'<div class="alert alert-danger">Erro: {str(e)}</div>', status=400)

@login_required
@require_http_methods(["POST"])
def remove_from_cart(request):
    """Remover item do carrinho"""
    try:
        data = json.loads(request.body)
        sale_item_id = data.get('item_id')
        
        sale_item = get_object_or_404(SaleItem, id=sale_item_id)
        sale = sale_item.sale
        
        # Verificar se o usuário é o operador
        if sale.operator != request.user:
            return HttpResponse('Não autorizado', status=403)
        
        sale_item.delete()
        
        # Atualizar totais da venda
        update_sale_totals(sale)
        
        # Renderizar o carrinho atualizado
        html = render_to_string('sales/cart_items.html', {'sale': sale})
        return HttpResponse(html)
        
    except Exception as e:
        return HttpResponse(f'<div class="alert alert-danger">Erro: {str(e)}</div>', status=400)

@login_required
@require_http_methods(["POST"])
def update_item_quantity(request):
    """Atualizar quantidade de item no carrinho"""
    try:
        data = json.loads(request.body)
        sale_item_id = data.get('item_id')
        quantity = int(data.get('quantity', 1))
        
        if quantity <= 0:
            return remove_from_cart(request)
        
        sale_item = get_object_or_404(SaleItem, id=sale_item_id)
        sale = sale_item.sale
        
        # Verificar se o usuário é o operador
        if sale.operator != request.user:
            return HttpResponse('Não autorizado', status=403)
        
        sale_item.quantity = quantity
        sale_item.save()
        
        # Atualizar totais da venda
        update_sale_totals(sale)
        
        # Renderizar o carrinho atualizado
        html = render_to_string('sales/cart_items.html', {'sale': sale})
        return HttpResponse(html)
        
    except Exception as e:
        return HttpResponse(f'<div class="alert alert-danger">Erro: {str(e)}</div>', status=400)

@login_required
@require_http_methods(["POST"])
def apply_discount(request):
    """Aplicar desconto à venda"""
    try:
        data = json.loads(request.body)
        discount_percentage = Decimal(data.get('discount', 0))
        
        # Obter venda pendente
        sale = Sale.objects.filter(operator=request.user, status='pending').first()
        if not sale:
            return HttpResponse('Nenhuma venda aberta', status=400)
        
        if discount_percentage < 0 or discount_percentage > 100:
            return HttpResponse('Desconto inválido', status=400)
        
        sale.discount_percentage = discount_percentage
        update_sale_totals(sale)
        
        # Renderizar o resumo atualizado
        html = render_to_string('sales/sale_summary.html', {'sale': sale})
        return HttpResponse(html)
        
    except Exception as e:
        return HttpResponse(f'<div class="alert alert-danger">Erro: {str(e)}</div>', status=400)

@login_required
@require_http_methods(["POST"])
def checkout(request):
    """Finalizar a venda e processar pagamento"""
    try:
        data = json.loads(request.body)
        payment_method = data.get('payment_method', 'cash')
        customer_id = data.get('customer_id')
        
        # Obter venda pendente
        sale = Sale.objects.filter(operator=request.user, status='pending').first()
        if not sale or not sale.items.exists():
            return HttpResponse('Carrinho vazio', status=400)
        
        # Verificar estoque
        for item in sale.items.all():
            if item.product.current_stock < item.quantity:
                return HttpResponse(f'Estoque insuficiente de {item.product.name}', status=400)
        
        # Atualizar venda
        sale.status = 'completed'
        sale.save()
        
        # Criar pagamento
        payment = Payment.objects.create(
            sale=sale,
            method=payment_method,
            amount=sale.total,
            status='completed'
        )
        
        # Descontar estoque
        for item in sale.items.all():
            product = item.product
            product.current_stock -= item.quantity
            product.save()
        
        # Renderizar comprovante
        html = render_to_string('sales/receipt.html', {'sale': sale, 'payment': payment})
        return HttpResponse(html)
        
    except Exception as e:
        return HttpResponse(f'<div class="alert alert-danger">Erro: {str(e)}</div>', status=400)

@login_required
@require_http_methods(["POST"])
def cancel_sale(request):
    """Cancelar a venda atual"""
    try:
        sale = Sale.objects.filter(operator=request.user, status='pending').first()
        if not sale:
            return HttpResponse('Nenhuma venda aberta', status=400)
        
        sale.delete()
        
        return HttpResponse('<div class="alert alert-success">Venda cancelada</div>')
        
    except Exception as e:
        return HttpResponse(f'<div class="alert alert-danger">Erro: {str(e)}</div>', status=400)

def update_sale_totals(sale):
    """Atualizar os totais da venda"""
    items = sale.items.all()
    
    # Recalcular o total de cada item (em caso de mudança de quantidade)
    subtotal = Decimal(0)
    for item in items:
        # Recalcular total do item
        item.total = (item.unit_price * item.quantity) - item.discount_amount
        item.save()
        subtotal += item.total
    
    # Calcular desconto
    discount_amount = Decimal(subtotal) * (sale.discount_percentage / Decimal(100))
    
    # Calcular total
    total = Decimal(subtotal) - discount_amount
    
    # Atualizar venda
    sale.subtotal = subtotal
    sale.discount_amount = discount_amount
    sale.total = total
    sale.save()

@login_required(login_url='login')
def sales_list(request):
    """Listagem de vendas"""
    sales = Sale.objects.filter(status='completed').order_by('-created_at')
    
    # Filtro por data
    date_filter = request.GET.get('date', '')
    if date_filter:
        sales = sales.filter(created_at__date=date_filter)
    
    context = {
        'sales': sales,
        'date_filter': date_filter,
    }
    return render(request, 'sales/sales_list.html', context)

@login_required(login_url='login')
def sales_detail(request, pk):
    """Detalhes de uma venda"""
    sale = get_object_or_404(Sale, pk=pk)
    context = {'sale': sale}
    return render(request, 'sales/sales_detail.html', context)