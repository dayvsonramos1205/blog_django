from django.core.management.base import BaseCommand
from backend.products.models import Product
import requests
from django.http import JsonResponse

# Mapeamento de palavras-chave para URLs de imagens
PRODUCT_IMAGES = {
	'Balde' : 'https://portalamazonia.com/wp-content/uploads/2022/02/b2ap3_large_capa-materias.png',
	'Notebook': 'https://images.unsplash.com/photo-1588872657378-84dc32442898?w=400&h=400&fit=crop',
	'Mouse': 'https://images.unsplash.com/photo-1527814050087-3793815479db?w=400&h=400&fit=crop',
	'Teclado': 'https://images.unsplash.com/photo-1587829191301-a3e8f1d0b6e9?w=400&h=400&fit=crop',
	'Monitor': 'https://img.freepik.com/fotos-gratis/dispositivo-digital-com-monitor-curvilineo-de-computador_53876-97324.jpg?semt=ais_hybrid&w=740&q=80',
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
	return None

class Command(BaseCommand):
	help = 'Atualiza as imagens de todos os produtos automaticamente'

	def add_arguments(self, parser):
		parser.add_argument(
			'--force',
			action='store_true',
			help='Força a atualização mesmo que o produto já tenha imagem',
		)

	def handle(self, *args, **options):
		force = options.get('force', False)
		products = Product.objects.filter(is_active=True)
		
		updated_count = 0
		skipped_count = 0
		error_count = 0
		
		self.stdout.write(f'\n🔍 Processando {products.count()} produtos...\n')
		
		for product in products:
			# Pular se já tem imagem e não é force
			if product.image_url and not force:
				skipped_count += 1
				continue
			
			try:
				image_url = get_image_url_for_product(product.name)
				
				if image_url:
					product.image_url = image_url
					product.save(update_fields=['image_url'])
					self.stdout.write(
						self.style.SUCCESS(f'✅ {product.name} ({product.sku})')
					)
					updated_count += 1
				else:
					self.stdout.write(
						self.style.WARNING(f'⚠️  {product.name} - Sem imagem encontrada')
					)
					error_count += 1
					
			except Exception as e:
				self.stdout.write(
					self.style.ERROR(f'❌ {product.name} - Erro: {str(e)}')
				)
				error_count += 1
		
		self.stdout.write(f'\n' + '='*50)
		self.stdout.write(self.style.SUCCESS(f'✅ Atualizados: {updated_count}'))
		self.stdout.write(self.style.WARNING(f'⏭️  Pulados: {skipped_count}'))
		self.stdout.write(self.style.ERROR(f'❌ Erros: {error_count}'))
		self.stdout.write('='*50 + '\n')
