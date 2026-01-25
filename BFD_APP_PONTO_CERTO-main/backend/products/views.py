from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.core.files.base import ContentFile
from .models import Product, Category
from .forms import ProductForm, CategoryForm
import requests
from io import BytesIO


@login_required(login_url='login')
def list(request):
	"""Listagem de produtos com opção de edição e busca"""
	products = Product.objects.filter(is_active=True).order_by('name')
	
	# Filtro de busca
	search_query = request.GET.get('search', '').strip()
	if search_query:
		from django.db.models import Q
		products = products.filter(
			Q(name__icontains=search_query) | 
			Q(sku__icontains=search_query) |
			Q(barcode__icontains=search_query)
		)
	
	# Se for requisição HTMX, renderiza apenas o grid
	if request.headers.get('HX-Request'):
		return render(request, 'products/products_grid.html', {'products': products})
	
	context = {
		'products': products,
		'search_query': search_query
	}
	return render(request, 'products/list.html', context)

@login_required(login_url='login')
def product_detail(request, pk):
	"""Detalhes do produto"""
	product = get_object_or_404(Product, pk=pk)
	context = {'product': product}
	return render(request, 'products/product_detail.html', context)

@login_required(login_url='login')
def product_edit(request, pk):
	"""Editar produto"""
	product = get_object_or_404(Product, pk=pk)
	
	if request.method == 'POST':
		form = ProductForm(request.POST, request.FILES, instance=product)
		if form.is_valid():
			form.save()
			messages.success(request, f'✅ Produto {product.name} atualizado com sucesso!')
			return redirect('backend.products:detail', pk=product.pk)
		else:
			messages.error(request, '❌ Erro ao atualizar produto')
	else:
		form = ProductForm(instance=product)
	
	context = {'form': form, 'product': product, 'edit': True}
	return render(request, 'products/product_form.html', context)

@login_required(login_url='login')
def product_create(request):
	"""Criar novo produto"""
	if request.method == 'POST':
		form = ProductForm(request.POST, request.FILES)
		if form.is_valid():
			product = form.save()
			messages.success(request, f'✅ Produto {product.name} criado com sucesso!')
			return redirect('backend.products:detail', pk=product.pk)
		else:
			messages.error(request, '❌ Erro ao criar produto')
	else:
		form = ProductForm()
	
	context = {'form': form, 'edit': False}
	return render(request, 'products/product_form.html', context)

@login_required(login_url='login')
def product_delete(request, pk):
	"""Deletar produto (soft delete - apenas marca como inativo)"""
	product = get_object_or_404(Product, pk=pk)
	
	if request.method == 'POST':
		product.is_active = False
		product.save()
		messages.success(request, f'✅ Produto {product.name} removido!')
		return redirect('backend.products:list')
	
	context = {'product': product}
	return render(request, 'products/product_confirm_delete.html', context)

@login_required(login_url='login')
def category_create(request):
	if request.method == 'POST':
		form = CategoryForm(request.POST)
		if form.is_valid():
			form.save()
			messages.success(request, '✅ Categoria criada com sucesso!')
			return redirect('backend.products:category_list')
	else:
		form = CategoryForm()
	return render(request, 'products/category_form.html', {'form': form})

@login_required(login_url='login')
def category_list(request):
	categories = Category.objects.all()
	return render(request, 'products/category_list.html', {'categories': categories})

@login_required(login_url='login')
def category_edit(request, pk):
	"""Editar categoria"""
	category = get_object_or_404(Category, pk=pk)
	
	if request.method == 'POST':
		form = CategoryForm(request.POST, instance=category)
		if form.is_valid():
			form.save()
			messages.success(request, f'✅ Categoria {category.name} atualizada com sucesso!')
			return redirect('backend.products:category_list')
		else:
			messages.error(request, '❌ Erro ao atualizar categoria')
	else:
		form = CategoryForm(instance=category)
	
	context = {'form': form, 'category': category, 'edit': True}
	return render(request, 'products/category_form.html', context)

@login_required(login_url='login')
def category_delete(request, pk):
	"""Deletar categoria"""
	category = get_object_or_404(Category, pk=pk)
	
	if request.method == 'POST':
		category.delete()
		messages.success(request, f'✅ Categoria {category.name} removida com sucesso!')
		return redirect('backend.products:category_list')
	
	context = {'category': category}
	return render(request, 'products/category_confirm_delete.html', context)

# Mapeamento de palavras-chave para URLs de imagens
PRODUCT_IMAGES = {
	'Notebook': 'https://images.unsplash.com/photo-1588872657378-84dc32442898?w=400&h=400&fit=crop',
	'Mouse': 'https://images.unsplash.com/photo-1527814050087-3793815479db?w=400&h=400&fit=crop',
	'Teclado': 'https://images.unsplash.com/photo-1587829191301-a3e8f1d0b6e9?w=400&h=400&fit=crop',
	'Monitor': 'https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=400&h=400&fit=crop',
	'Webcam': 'https://images.unsplash.com/photo-1598531150149-176b1faaea35?w=400&h=400&fit=crop',
	'Headphone': 'https://images.unsplash.com/photo-1487215078519-e21cc028cb29?w=400&h=400&fit=crop',
	'Impressora': 'https://images.unsplash.com/photo-1595432707802-0b7b6ce6b548?w=400&h=400&fit=crop',
	'Scanner': 'https://images.unsplash.com/photo-1554188458-e38b13e5c9f0?w=400&h=400&fit=crop',
	'Roteador': 'https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?w=400&h=400&fit=crop',
	'Hub USB': 'https://images.unsplash.com/photo-1625948515291-69613efd103f?w=400&h=400&fit=crop',
	'Processador': 'https://images.unsplash.com/photo-1591290621749-d26f0c1fa23b?w=400&h=400&fit=crop',
	'Placa de Vídeo': 'https://images.unsplash.com/photo-1591290621749-d26f0c1fa23b?w=400&h=400&fit=crop',
	'Memória RAM': 'https://images.unsplash.com/photo-1591290621749-d26f0c1fa23b?w=400&h=400&fit=crop',
	'SSD': 'https://images.unsplash.com/photo-1578468118340-f1e9e557f0ba?w=400&h=400&fit=crop',
	'Arroz': 'https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&h=400&fit=crop',
	'Feijão': 'https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&h=400&fit=crop',
	'Açúcar': 'https://images.unsplash.com/photo-1558312503-a5cca9e73482?w=400&h=400&fit=crop',
	'Café': 'https://images.unsplash.com/photo-1559056199-641a0ac8b3f2?w=400&h=400&fit=crop',
	'Chocolate': 'https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=400&h=400&fit=crop',
	'Pão': 'https://images.unsplash.com/photo-1535920527894-aa92b04d5f2a?w=400&h=400&fit=crop',
	'Leite': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop',
	'Queijo': 'https://images.unsplash.com/photo-1452195536704-9149d8b8b59e?w=400&h=400&fit=crop',
	'Carne': 'https://images.unsplash.com/photo-1606787620884-c87db24dfef0?w=400&h=400&fit=crop',
	'Frango': 'https://images.unsplash.com/photo-1598103442097-8b74394b95c6?w=400&h=400&fit=crop',
	'Peixe': 'https://images.unsplash.com/photo-1571407614642-23f1943db023?w=400&h=400&fit=crop',
	'Camiseta': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400&h=400&fit=crop',
	'Calça': 'https://images.unsplash.com/photo-1542272604-787c62d465d1?w=400&h=400&fit=crop',
	'Jaqueta': 'https://images.unsplash.com/photo-1539533057592-4d88246466f9?w=400&h=400&fit=crop',
	'Sapato': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400&h=400&fit=crop',
	'Bolsa': 'https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=400&h=400&fit=crop',
	'Mochila': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400&h=400&fit=crop',
	'Livro': 'https://images.unsplash.com/photo-1507842872343-583f20270319?w=400&h=400&fit=crop',
	'Bola': 'https://images.unsplash.com/photo-1571902943202-507ec2618e8f?w=400&h=400&fit=crop',
	'Smartwatch': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&h=400&fit=crop',
	'Câmera': 'https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=400&h=400&fit=crop',
	'Fone': 'https://images.unsplash.com/photo-1487215078519-e21cc028cb29?w=400&h=400&fit=crop',
}

def get_image_url_for_product(product_name):
	"""Busca URL de imagem para um produto"""
	for keyword, url in PRODUCT_IMAGES.items():
		if keyword.lower() in product_name.lower():
			return url
	# Se não encontrar, retorna None
	return None

@login_required(login_url='login')
def update_product_image(request, pk):
	"""Atualiza automaticamente a imagem do produto baseado no nome"""
	product = get_object_or_404(Product, pk=pk)
	
	try:
		# Busca URL da imagem
		image_url = get_image_url_for_product(product.name)
		
		if not image_url:
			return JsonResponse({
				'success': False,
				'message': '❌ Nenhuma imagem encontrada para este produto'
			})
		
		# Armazena a URL da imagem no banco de dados
		product.image_url = image_url
		product.save()
		
		return JsonResponse({
			'success': True,
			'message': f'✅ Imagem atualizada com sucesso!',
			'image_url': image_url
		})
		
	except requests.exceptions.RequestException as e:
		return JsonResponse({
			'success': False,
			'message': f'❌ Erro ao buscar imagem: {str(e)}'
		})
	except Exception as e:
		return JsonResponse({
			'success': False,
			'message': f'❌ Erro ao atualizar imagem: {str(e)}'
		})
