# 🚀 Quick Start - PDV com HTMX

## Iniciar em 5 minutos

### 1. Migrações
```bash
python manage.py migrate
```

### 2. Criar Superusuário
```bash
python manage.py createsuperuser
```

### 3. Carregar Produtos de Teste
```bash
python manage.py seed_pdv_products
```

### 4. Iniciar Servidor
```bash
python manage.py runserver
```

### 5. Acessar
- **Admin**: http://localhost:8000/admin
- **PDV**: http://localhost:8000/pos/

---

## Fluxo de Uso Completo

### 1️⃣ Login
Acesse http://localhost:8000/admin com seu superusuário

### 2️⃣ Abrir Caixa
- Vá para `Caixa` > `Sessões`
- Clique em "Abrir Sessão"
- Defina saldo inicial

### 3️⃣ Acessar PDV
- Clique em `PDV` na navbar
- Página principal do ponto de venda

### 4️⃣ Buscar Produtos
- Digite no campo "Código, SKU ou Nome"
- Mínimo 2 caracteres
- Clique no produto desejado

### 5️⃣ Gerenciar Carrinho
- **Aumentar/Diminuir**: Use os campos de quantidade
- **Remover**: Clique no ícone de lixeira
- Totais atualizam automaticamente

### 6️⃣ Aplicar Desconto
- Digite % no campo "Desconto"
- Veja o valor atualizado

### 7️⃣ Finalizar Venda
- Escolha forma de pagamento
- Clique "Finalizar Venda"
- Veja o comprovante
- Opção de impressão

---

## 📊 Funcionalidades

### ✅ Busca de Produtos
- Campo com autocomplete
- Busca por nome, SKU ou código de barras
- Debounce de 500ms para não sobrecarregar

### ✅ Carrinho Dinâmico
- Adicionar/remover itens sem refresh
- Atualizar quantidade em tempo real
- Cálculo automático de totais

### ✅ Desconto
- Percentual ou valor fixo
- Aplicação dinâmica
- Validação de limites

### ✅ Checkout
- Múltiplas formas de pagamento
- Verificação de estoque
- Geração de comprovante
- Impressão integrada

---

## 🛠 API HTMX

### Componentes Utilizados

```javascript
// Buscar produtos
hx-get="/sales/api/search-products/?q=termo"

// Adicionar ao carrinho
hx-post="/sales/api/add-to-cart/"
hx-vals='{"product_id": 1, "quantity": 1}'

// Remover do carrinho
hx-post="/sales/api/remove-from-cart/"
hx-vals='{"item_id": 5}'

// Atualizar quantidade
hx-post="/sales/api/update-quantity/"
hx-vals='{"item_id": 5, "quantity": 3}'

// Aplicar desconto
hx-post="/sales/api/apply-discount/"
hx-vals='{"discount": 10}'

// Checkout
hx-post="/sales/api/checkout/"
hx-vals='{"payment_method": "cash"}'

// Cancelar venda
hx-post="/sales/api/cancel-sale/"
```

---

## 📁 Arquivos Principais

```
backend/sales/
├── views.py           # Lógica HTMX
├── urls.py            # Endpoints
├── models.py          # Sale, SaleItem, Payment
└── tests_htmx.py      # Testes

backend/templates/sales/
├── pos.html           # Página principal
├── cart_items.html    # Lista do carrinho
├── product_list.html  # Resultados da busca
├── sale_summary.html  # Resumo
└── receipt.html       # Comprovante
```

---

## ⚙️ Configuração

### Dependências
```bash
pip install django>=6.0
pip install django-htmx
pip install djangorestframework
pip install crispy-forms
```

### Settings.py
```python
INSTALLED_APPS = [
    'django_htmx',
    'backend.sales',
    # ...
]

MIDDLEWARE = [
    'django_htmx.middleware.HtmxMiddleware',
    # ...
]
```

---

## 🧪 Testes

### Executar Testes
```bash
pytest backend/sales/tests_htmx.py -v

# Com coverage
pytest backend/sales/tests_htmx.py --cov
```

### Casos Cobertos
✅ Login requerido
✅ Busca de produtos
✅ Adicionar ao carrinho
✅ Remover do carrinho
✅ Atualizar quantidade
✅ Aplicar desconto
✅ Checkout
✅ Cancelar venda

---

## 🐛 Problemas Comuns

### "Carrinho não atualiza"
```bash
# Verificar se HTMX está carregado
# DevTools > Network > Verificar requisições XHR
```

### "Produtos não aparecem"
```bash
# Verificar estoque
# is_active = True
# current_stock > 0
```

### "Desconto não funciona"
```bash
# Desconto deve estar entre 0-100%
# Venda deve ter itens
```

---

## 📈 Roadmap

- [x] Busca de produtos
- [x] Carrinho dinâmico
- [x] Sistema de desconto
- [x] Checkout completo
- [ ] Leitor de código de barras
- [ ] Múltiplos caixas
- [ ] Dashboard em tempo real
- [ ] API REST completa
- [ ] App mobile
- [ ] Devolução de produtos

---

## 📝 Notas

- Sistema usa transações atômicas para checkout
- Estoque é decrementado apenas no checkout
- Vendas pendentes são salvas automaticamente
- Cada operador tem seu carrinho independente
- Comprovante pode ser impresso via Ctrl+P

---

**Desenvolvido com ❤️ usando Django + HTMX**
