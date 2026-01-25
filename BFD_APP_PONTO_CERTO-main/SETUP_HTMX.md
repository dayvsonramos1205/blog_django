# Setup HTMX PDV

## Pré-requisitos

```bash
# Python 3.9+
python --version

# Django 6.0+
pip install django>=6.0
```

## Instalação

### 1. Clonar o Repositório
```bash
git clone <repo-url>
cd BFD_APP_PONTO_CERTO
```

### 2. Criar Ambiente Virtual
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 3. Instalar Dependências
```bash
pip install -r requirements.txt
```

### 4. Configurar Variáveis de Ambiente
```bash
cp .env.example .env
# Editar .env com suas configurações
```

### 5. Executar Migrações
```bash
python manage.py migrate
```

### 6. Criar Superusuário
```bash
python manage.py createsuperuser
```

### 7. Carregar Dados de Teste (opcional)
```bash
python manage.py loaddata products categories
```

### 8. Iniciar o Servidor
```bash
python manage.py runserver
```

## Usando Docker Compose

```bash
# Iniciar serviços
docker-compose up -d

# Ver logs
docker-compose logs -f

# Parar serviços
docker-compose down
```

## Primeiros Passos

1. **Acesse o painel admin**: http://localhost:8000/admin
2. **Crie produtos**: Admin > Produtos > Adicionar Produto
3. **Crie uma categoria**: Admin > Categorias > Adicionar Categoria
4. **Abra sessão de caixa**: http://localhost:8000/cash/sessions
5. **Acesse o PDV**: http://localhost:8000/pos/

## Estrutura de Componentes HTMX

### Busca de Produtos
- **Endpoint**: `/sales/api/search-products/`
- **Método**: GET
- **Parâmetro**: `q` (query string)
- **Retorna**: HTML com lista de produtos

### Adicionar ao Carrinho
- **Endpoint**: `/sales/api/add-to-cart/`
- **Método**: POST
- **Dados**: `{"product_id": int, "quantity": int}`
- **Retorna**: HTML do carrinho atualizado

### Remover do Carrinho
- **Endpoint**: `/sales/api/remove-from-cart/`
- **Método**: POST
- **Dados**: `{"item_id": int}`
- **Retorna**: HTML do carrinho atualizado

### Atualizar Quantidade
- **Endpoint**: `/sales/api/update-quantity/`
- **Método**: POST
- **Dados**: `{"item_id": int, "quantity": int}`
- **Retorna**: HTML do carrinho atualizado

### Aplicar Desconto
- **Endpoint**: `/sales/api/apply-discount/`
- **Método**: POST
- **Dados**: `{"discount": float}`
- **Retorna**: HTML do resumo atualizado

### Finalizar Venda
- **Endpoint**: `/sales/api/checkout/`
- **Método**: POST
- **Dados**: `{"payment_method": string}`
- **Retorna**: HTML com comprovante

### Cancelar Venda
- **Endpoint**: `/sales/api/cancel-sale/`
- **Método**: POST
- **Retorna**: Mensagem de sucesso

## Testando com cURL

```bash
# Buscar produtos
curl -X GET "http://localhost:8000/sales/api/search-products/?q=produto"

# Adicionar ao carrinho
curl -X POST "http://localhost:8000/sales/api/add-to-cart/" \
  -H "Content-Type: application/json" \
  -d '{"product_id": 1, "quantity": 2}'

# Aplicar desconto
curl -X POST "http://localhost:8000/sales/api/apply-discount/" \
  -H "Content-Type: application/json" \
  -d '{"discount": 10}'
```

## Executar Testes

```bash
# Todos os testes
pytest

# Apenas testes do PDV
pytest backend/sales/tests_htmx.py

# Com coverage
pytest --cov=backend.sales
```

## Troubleshooting

### Erro: "No such table: sales_sale"
```bash
python manage.py migrate
```

### Erro: CSRF token missing
Certifique-se de que `django_htmx.middleware.HtmxMiddleware` está configurado em `MIDDLEWARE` no settings.py

### Erro: 404 em endpoints HTMX
Verifique se as URLs estão incluídas corretamente no `urls.py` principal:
```python
path('sales/', include('backend.sales.urls')),
```

### Produtos não aparecem na busca
1. Certifique-se de que `is_active=True`
2. Verifique se `current_stock > 0`
3. Produtos devem ter uma categoria

## Melhorias Futuras

- [x] Implementar HTMX no PDV
- [ ] Integrar WebSocket para múltiplos operadores
- [ ] Sistema de cupom com QR code
- [ ] Integração com impressora térmica
- [ ] Devolução de produtos
- [ ] Relatórios em tempo real
- [ ] App mobile para consulta de preços
