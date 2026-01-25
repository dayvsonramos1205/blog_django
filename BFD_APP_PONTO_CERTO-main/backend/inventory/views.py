from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .models import StockMovement
from backend.products.models import Product


@login_required(login_url='login')
def movements(request):
	"""Lista de movimentações de estoque com opção de adicionar/remover"""
	if request.method == 'POST':
		# Adicionar movimentação
		try:
			product_id = request.POST.get('product_id')
			movement_type = request.POST.get('movement_type')
			quantity = int(request.POST.get('quantity', 0))
			reason = request.POST.get('reason', '')
			
			if quantity <= 0:
				messages.error(request, '❌ A quantidade deve ser maior que zero.')
				return redirect('backend.inventory:movements')
			
			product = get_object_or_404(Product, id=product_id)
			
			# Atualizar estoque do produto
			if movement_type == 'in':
				product.current_stock += quantity
				messages.success(request, f'✅ Entrada de {quantity} unidades de {product.name}')
			elif movement_type == 'out':
				if product.current_stock < quantity:
					messages.error(request, f'❌ Estoque insuficiente! Disponível: {product.current_stock}')
					return redirect('backend.inventory:movements')
				product.current_stock -= quantity
				messages.success(request, f'✅ Saída de {quantity} unidades de {product.name}')
			elif movement_type == 'adjustment':
				difference = quantity - product.current_stock
				product.current_stock = quantity
				messages.success(request, f'✅ Ajuste de estoque para {quantity} unidades')
			
			product.save()
			
			# Registrar movimentação
			StockMovement.objects.create(
				product=product,
				movement_type=movement_type,
				quantity=quantity,
				unit_cost=product.unit_cost,
				user=request.user,
				reason=reason
			)
			
		except Exception as e:
			messages.error(request, f'❌ Erro: {str(e)}')
		
		return redirect('backend.inventory:movements')
	
	# GET - Listar movimentações
	movements_list = StockMovement.objects.select_related('product', 'user').order_by('-created_at')[:100]
	products = Product.objects.filter(is_active=True).order_by('name')
	
	context = {
		'movements': movements_list,
		'products': products,
		'movement_types': StockMovement.MOVEMENT_TYPES,
	}
	return render(request, 'inventory/movements.html', context)
