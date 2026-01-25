import random
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from backend.products.models import Product, Category
import requests
from io import BytesIO

class Command(BaseCommand):
    help = 'Adiciona 100 produtos com fotos baixadas da internet ao banco de dados'

    # Mapeamento de palavras-chave para URLs de imagens
    PRODUCT_IMAGES = {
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
        'Pendrive': 'https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?w=400&h=400&fit=crop',
        'Cartão SD': 'https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?w=400&h=400&fit=crop',
        'Cabo HDMI': 'https://images.unsplash.com/photo-1625948515291-69613efd103f?w=400&h=400&fit=crop',
        'Fonte': 'https://images.unsplash.com/photo-1625948515291-69613efd103f?w=400&h=400&fit=crop',
        'Processador': 'https://images.unsplash.com/photo-1591290621749-d26f0c1fa23b?w=400&h=400&fit=crop',
        'Placa de Vídeo': 'https://images.unsplash.com/photo-1591290621749-d26f0c1fa23b?w=400&h=400&fit=crop',
        'Memória RAM': 'https://images.unsplash.com/photo-1591290621749-d26f0c1fa23b?w=400&h=400&fit=crop',
        'SSD': 'https://images.unsplash.com/photo-1578468118340-f1e9e557f0ba?w=400&h=400&fit=crop',
        'HD': 'https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?w=400&h=400&fit=crop',
        'Arroz': 'https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&h=400&fit=crop',
        'Feijão': 'https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&h=400&fit=crop',
        'Açúcar': 'https://images.unsplash.com/photo-1558312503-a5cca9e73482?w=400&h=400&fit=crop',
        'Sal': 'https://images.unsplash.com/photo-1559827260-dc66d52bef19?w=400&h=400&fit=crop',
        'Óleo': 'https://images.unsplash.com/photo-1625948515291-69613efd103f?w=400&h=400&fit=crop',
        'Café': 'https://images.unsplash.com/photo-1559056199-641a0ac8b3f2?w=400&h=400&fit=crop',
        'Chocolate': 'https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=400&h=400&fit=crop',
        'Pão': 'https://images.unsplash.com/photo-1535920527894-aa92b04d5f2a?w=400&h=400&fit=crop',
        'Leite': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop',
        'Queijo': 'https://images.unsplash.com/photo-1452195536704-9149d8b8b59e?w=400&h=400&fit=crop',
        'Presunto': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop',
        'Ovo': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop',
        'Frango': 'https://images.unsplash.com/photo-1598103442097-8b74394b95c6?w=400&h=400&fit=crop',
        'Carne': 'https://images.unsplash.com/photo-1606787620884-c87db24dfef0?w=400&h=400&fit=crop',
        'Peixe': 'https://images.unsplash.com/photo-1571407614642-23f1943db023?w=400&h=400&fit=crop',
        'Coca-Cola': 'https://images.unsplash.com/photo-1554866585-acbb2d581312?w=400&h=400&fit=crop',
        'Suco': 'https://images.unsplash.com/photo-1600271886742-f049cd451bba?w=400&h=400&fit=crop',
        'Cerveja': 'https://images.unsplash.com/photo-1594736797933-d0501ba2fe65?w=400&h=400&fit=crop',
        'Vinho': 'https://images.unsplash.com/photo-1584999565337-40f3f31c58a3?w=400&h=400&fit=crop',
        'Energético': 'https://images.unsplash.com/photo-1554866585-acbb2d581312?w=400&h=400&fit=crop',
        'Água': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop',
        'Chá': 'https://images.unsplash.com/photo-1597318372596-8c85e4f39fd6?w=400&h=400&fit=crop',
        'Refrigerante': 'https://images.unsplash.com/photo-1554866585-acbb2d581312?w=400&h=400&fit=crop',
        'Camiseta': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400&h=400&fit=crop',
        'Calça': 'https://images.unsplash.com/photo-1542272604-787c62d465d1?w=400&h=400&fit=crop',
        'Jaqueta': 'https://images.unsplash.com/photo-1539533057592-4d88246466f9?w=400&h=400&fit=crop',
        'Sapato': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400&h=400&fit=crop',
        'Meia': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop',
        'Boné': 'https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=400&h=400&fit=crop',
        'Cachecol': 'https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=400&h=400&fit=crop',
        'Luva': 'https://images.unsplash.com/photo-1614564355294-cb1aea458c5e?w=400&h=400&fit=crop',
        'Bolsa': 'https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=400&h=400&fit=crop',
        'Mochila': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400&h=400&fit=crop',
        'Shorts': 'https://images.unsplash.com/photo-1542272604-787c62d465d1?w=400&h=400&fit=crop',
        'Vestido': 'https://images.unsplash.com/photo-1595777712802-69f6ecc80c15?w=400&h=400&fit=crop',
        'Blusa': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400&h=400&fit=crop',
        'Suéter': 'https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=400&h=400&fit=crop',
        'Cardigan': 'https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=400&h=400&fit=crop',
        'Detergente': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop',
        'Desinfetante': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop',
        'Água Sanitária': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop',
        'Sabão': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop',
        'Esponja': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop',
        'Pano': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop',
        'Vassoura': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop',
        'Rodo': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop',
        'Balde': 'https://portalamazonia.com/wp-content/uploads/2022/02/b2ap3_large_capa-materias.png',
        'Mop': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop',
        'Harry Potter': 'https://images.unsplash.com/photo-150784272343-583f20270319?w=400&h=400&fit=crop',
        'Senhor dos Anéis': 'https://images.unsplash.com/photo-1507842872343-583f20270319?w=400&h=400&fit=crop',
        'Pequeno Príncipe': 'https://images.unsplash.com/photo-1507842872343-583f20270319?w=400&h=400&fit=crop',
        'Livro': 'https://images.unsplash.com/photo-1507842872343-583f20270319?w=400&h=400&fit=crop',
        'Bola': 'https://images.unsplash.com/photo-1571902943202-507ec2618e8f?w=400&h=400&fit=crop',
        'Futebol': 'https://images.unsplash.com/photo-1461896836934-ffe607ba8211?w=400&h=400&fit=crop',
        'Basquete': 'https://images.unsplash.com/photo-1546519638-68711109d298?w=400&h=400&fit=crop',
        'Raquete': 'https://images.unsplash.com/photo-1554224311-beee415c201f?w=400&h=400&fit=crop',
        'Vôlei': 'https://images.unsplash.com/photo-1461896836934-ffe607ba8211?w=400&h=400&fit=crop',
        'Fone': 'https://images.unsplash.com/photo-1487215078519-e21cc028cb29?w=400&h=400&fit=crop',
        'Smartwatch': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&h=400&fit=crop',
        'Câmera': 'https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=400&h=400&fit=crop',
        'Powerbank': 'https://images.unsplash.com/photo-1625948515291-69613efd103f?w=400&h=400&fit=crop',
        'Carregador': 'https://images.unsplash.com/photo-1625948515291-69613efd103f?w=400&h=400&fit=crop',
        'Bluetooth': 'https://images.unsplash.com/photo-1487215078519-e21cc028cb29?w=400&h=400&fit=crop',
        'Speaker': 'https://images.unsplash.com/photo-1487215078519-e21cc028cb29?w=400&h=400&fit=crop',
        'Microphone': 'https://images.unsplash.com/photo-1470225620780-dba8ba36b745?w=400&h=400&fit=crop',
        'Ring Light': 'https://images.unsplash.com/photo-1611532736597-de2d4265fba3?w=400&h=400&fit=crop',
    }

    def get_image_url_for_product(self, product_name):
        """Obtém a URL da imagem baseada no nome do produto"""
        for key, url in self.PRODUCT_IMAGES.items():
            if key.lower() in product_name.lower():
                return url
        # Se não encontrar, retorna uma imagem padrão
        return 'https://images.unsplash.com/photo-1599599810694-b5ac4dd33c4f?w=400&h=400&fit=crop'

    def download_image(self, url, product_name):
        """Baixa a imagem da URL"""
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                return ContentFile(response.content)
        except Exception as e:
            self.stdout.write(self.style.WARNING(f'⚠️  Erro ao baixar imagem para {product_name}: {str(e)}'))
        return None

    def handle(self, *args, **options):
        # Dados de exemplo
        categories_data = [
            'Eletrônicos',
            'Alimentos',
            'Bebidas',
            'Vestuário',
            'Higiene e Limpeza',
            'Livros',
            'Esportes',
            'Brinquedos',
            'Casa e Decoração',
            'Beleza',
        ]

        product_names = [
            'Notebook', 'Mouse', 'Teclado', 'Monitor', 'Webcam',
            'Headphone', 'Impressora', 'Scanner', 'Roteador', 'Hub USB',
            'Pendrive', 'Cartão SD', 'Cabo HDMI', 'Fonte 600W', 'Processador',
            'Placa de Vídeo', 'Memória RAM', 'SSD 240GB', 'SSD 480GB', 'HD Externo',
            'Arroz', 'Feijão', 'Açúcar', 'Sal', 'Óleo',
            'Café', 'Chocolate', 'Pão', 'Leite', 'Queijo',
            'Presunto', 'Ovo', 'Frango', 'Carne', 'Peixe',
            'Coca-Cola', 'Suco', 'Cerveja', 'Vinho', 'Energético',
            'Água', 'Chá', 'Refrigerante', 'Suco Natural', 'Leite Integral',
            'Camiseta', 'Calça', 'Jaqueta', 'Sapato', 'Meia',
            'Boné', 'Cachecol', 'Luva', 'Bolsa', 'Mochila',
            'Shorts', 'Vestido', 'Blusa', 'Suéter', 'Cardigan',
            'Detergente', 'Desinfetante', 'Água Sanitária', 'Sabão', 'Esponja',
            'Pano de Prato', 'Vassoura', 'Rodo', 'Balde', 'Mop',
            'Luva de Borracha', 'Sacos de Lixo', 'Papel Higiênico', 'Papel Toalha', 'Guardanapo',
            'Harry Potter', 'Senhor dos Anéis', 'O Pequeno Príncipe', 'Dom Casmurro', 'O Cortiço',
            'O Código Da Vinci', 'A Menina que Roubava Livros', 'O Diário', 'Cem Anos de Solidão', 'Orgulho e Preconceito',
            'A Revolução dos Bichos', 'O Hobbit', 'Livro Físico', 'Ficção Científica', 'Romance',
            'Bola de Futebol', 'Bola de Basquete', 'Raquete de Tênis', 'Bola de Vôlei', 'Mochila Esportiva',
            'Fone sem Fio', 'Smartwatch', 'Câmera Digital', 'Powerbank', 'Carregador Rápido',
            'Fone Bluetooth', 'Speaker Bluetooth', 'Microphone USB', 'Webcam 1080p', 'Ring Light',
        ]

        # Criar categorias
        categories = []
        for cat_name in categories_data:
            cat, created = Category.objects.get_or_create(
                name=cat_name,
                defaults={'description': f'Categoria de {cat_name}'}
            )
            categories.append(cat)

        self.stdout.write(self.style.SUCCESS(f'✅ {len(categories)} categorias criadas/encontradas'))

        # Criar 100 produtos
        created_count = 0
        for i in range(1, 101):
            try:
                sku = f'SKU{i:05d}'
                name = random.choice(product_names)
                category = random.choice(categories)
                unit_cost = round(random.uniform(10, 500), 2)
                sale_price = round(unit_cost * random.uniform(1.2, 2.5), 2)
                stock = random.randint(5, 100)

                # Criar produto
                product, created = Product.objects.get_or_create(
                    sku=sku,
                    defaults={
                        'name': f'{name} #{i}',
                        'description': f'Produto de alta qualidade - {name}',
                        'category': category,
                        'unit_cost': unit_cost,
                        'sale_price': sale_price,
                        'minimum_stock': 5,
                        'current_stock': stock,
                        'is_active': True,
                    }
                )

                if created:
                    # Obter URL da imagem correspondente ao produto
                    image_url = self.get_image_url_for_product(name)
                    image_content = self.download_image(image_url, name)
                    
                    if image_content:
                        image_name = f'product_{sku}.jpg'
                        product.image.save(image_name, image_content, save=True)
                        self.stdout.write(self.style.SUCCESS(f'✅ Produto {created_count + 1}/100: {product.name} - Imagem: {image_url.split("?")[0]}'))
                    else:
                        self.stdout.write(self.style.WARNING(f'⚠️  Produto {created_count + 1}/100: {product.name} - Sem imagem'))
                    
                    created_count += 1

            except Exception as e:
                self.stdout.write(self.style.ERROR(f'❌ Erro ao criar produto {i}: {str(e)}'))

        self.stdout.write(self.style.SUCCESS(f'\n✅ {created_count} produtos criados com sucesso!'))
        self.stdout.write(self.style.SUCCESS(f'📁 Imagens salvas em: /workspaces/BFD_APP_PONTO_CERTO/media/products/'))

