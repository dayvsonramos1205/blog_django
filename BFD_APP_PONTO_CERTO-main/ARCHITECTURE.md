# 🏗️ Arquitetura HTMX PDV

## Visão Geral da Arquitetura

```
┌─────────────────────────────────────────────────────────────┐
│                        Frontend (HTML/CSS)                  │
│  pos.html - Busca | Carrinho | Resumo | Pagamento          │
└────────────────────────────┬────────────────────────────────┘
                            │ HTMX Requests
                            │
┌────────────────────────────▼────────────────────────────────┐
│                    HTMX.org (1.9.10)                        │
│  GET/POST com atributos hx-get, hx-post, hx-target, etc    │
└────────────────────────────┬────────────────────────────────┘
                            │ HTTP
                            │
┌────────────────────────────▼────────────────────────────────┐
│                    Django Backend                           │
│  ├── Views (sales/views.py)                                │
│  ├── Models (sales/models.py)                              │
│  ├── URLs (sales/urls.py)                                  │
│  └── Templates (templates/sales/*.html)                    │
└────────────────────────────┬────────────────────────────────┘
                            │
┌────────────────────────────▼────────────────────────────────┐
│                    Database (PostgreSQL)                    │
│  ├── sales_sale                                            │
│  ├── sales_saleitem                                        │
│  └── sales_payment                                         │
└─────────────────────────────────────────────────────────────┘
```

---

## Fluxo de Dados

### 1. Busca de Produtos
```
Input "notebook"
    ↓
HTMX: hx-get="/sales/api/search-products/?q=notebook"
    ↓
views.search_products()
    ↓
Query: Product.objects.filter(name__icontains="notebook", is_active=True)
    ↓
Template: render product_list.html
    ↓
HTMX: hx-target="#product-list" hx-swap="innerHTML"
    ↓
DOM: Atualiza #product-list com resultados
```

### 2. Adicionar ao Carrinho
```
Click "Produto X"
    ↓
HTMX: hx-post="/sales/api/add-to-cart/"
      hx-vals='{"product_id": 1, "quantity": 1}'
    ↓
views.add_to_cart()
    ↓
Sale.objects.get_or_create(operator=user, status='pending')
    ↓
SaleItem.objects.create(sale=sale, product=product, quantity=1)
    ↓
update_sale_totals(sale)
    ↓
Template: render cart_items.html com sale.items.all
    ↓
HTMX: hx-target="#cart-items" hx-swap="innerHTML"
    ↓
DOM: Atualiza tabela de carrinho
```

### 3. Atualizar Quantidade
```
Input quantity = 5
    ↓
HTMX: hx-post="/sales/api/update-quantity/"
      hx-vals='{"item_id": 3, "quantity": 5}'
      hx-trigger="change"
    ↓
views.update_item_quantity()
    ↓
SaleItem.objects.get(id=3)
    ↓
sale_item.quantity = 5
sale_item.save()
    ↓
update_sale_totals(sale)
    ↓
Template: render cart_items.html
    ↓
HTMX: Atualiza carrinho + resumo
```

### 4. Aplicar Desconto
```
Input discount = 10%
    ↓
HTMX: hx-post="/sales/api/apply-discount/"
      hx-vals='{"discount": 10}'
    ↓
views.apply_discount()
    ↓
sale.discount_percentage = 10
update_sale_totals(sale)
    ↓
Template: render sale_summary.html
    ↓
HTMX: Atualiza #sale-summary
```

### 5. Checkout
```
Click "Finalizar Venda"
    ↓
HTMX: hx-post="/sales/api/checkout/"
      hx-vals='{"payment_method": "cash"}'
    ↓
views.checkout()
    ├── Verificar estoque
    ├── Criar Payment
    ├── Descontar estoque
    └── Marcar Sale como completed
    ↓
Template: render receipt.html (modal)
    ↓
HTMX: Insere comprovante no #checkout-modal
    ↓
JavaScript: Abre modal com Bootstrap
    ↓
Usuário pode imprimir ou nova venda
```

---

## Componentes HTMX Utilizados

### Atributos Principais

| Atributo | Uso | Exemplo |
|----------|-----|---------|
| `hx-get` | GET request | `hx-get="/api/search/"` |
| `hx-post` | POST request | `hx-post="/api/add/"` |
| `hx-target` | Elemento a atualizar | `hx-target="#list"` |
| `hx-swap` | Como atualizar | `hx-swap="innerHTML"` |
| `hx-trigger` | O que dispara | `hx-trigger="change"` |
| `hx-vals` | Dados a enviar | `hx-vals='{"id": 1}'` |
| `hx-confirm` | Confirmação | `hx-confirm="Tem certeza?"` |

### Exemplos de Swap

```html
<!-- Substitui conteúdo interno -->
<div hx-target="this" hx-swap="innerHTML">

<!-- Substitui elemento inteiro -->
<div hx-target="this" hx-swap="outerHTML">

<!-- Adiciona antes -->
<div hx-target="this" hx-swap="beforebegin">

<!-- Adiciona depois -->
<div hx-target="this" hx-swap="afterend">
```

---

## Responsabilidades

### Backend (Django)

1. **Autenticação**: Verificar login
2. **Autorização**: Verificar permissões
3. **Validação**: Validar dados
4. **Lógica de Negócio**: Calcular totais
5. **Persistência**: Salvar no banco
6. **Renderização**: Gerar HTML

### Frontend (HTMX)

1. **Captura de Eventos**: Keyup, change, click
2. **Requisições**: GET/POST
3. **Substituição de DOM**: innerHTML, outerHTML
4. **Interatividade**: Feedback visual
5. **Confirmações**: Modal de segurança

---

## Tratamento de Erros

### Backend
```python
try:
    # Lógica
    return HttpResponse(html)
except Exception as e:
    return HttpResponse(
        f'<div class="alert alert-danger">Erro: {str(e)}</div>',
        status=400
    )
```

### Frontend (HTMX Events)
```javascript
document.addEventListener('htmx:responseError', function(event) {
    console.error('Erro:', event.detail.xhr.status);
    // Mostrar notificação de erro
});
```

---

## Performance

### Otimizações Aplicadas

1. **Debounce em Busca**: 500ms
2. **Query Optimization**: select_related, prefetch_related
3. **Limite de Resultados**: máx 10 produtos
4. **Cache de Estoque**: verificação em tempo real
5. **Transações Atômicas**: checkout seguro

### Recomendações

```python
# Usar select_related para FK
products = Product.objects.select_related('category').filter(...)

# Usar prefetch_related para M2M
sales = Sale.objects.prefetch_related('items__product').filter(...)

# Usar count() ao invés de len()
if sale.items.count() > 0:
    pass
```

---

## Segurança

### Implementada

- ✅ CSRF protection
- ✅ Autenticação obrigatória
- ✅ Autorização (operador)
- ✅ Validação de entrada
- ✅ Sanitização de saída
- ✅ SQL injection prevention (ORM)

### Recomendações

```python
# Sempre validar entrada
quantity = int(request.POST.get('quantity', 1))
if quantity < 1 or quantity > 999:
    raise ValueError('Quantidade inválida')

# Sempre verificar permissões
if sale.operator != request.user:
    return HttpResponse('Não autorizado', status=403)

# Sempre usar ORM
product = get_object_or_404(Product, id=product_id)  # ✅ Seguro
# vs
product = Product.objects.raw(f'SELECT * WHERE id={id}')  # ❌ Inseguro
```

---

## Testes

### Cobertura Implementada

```
backend/sales/tests_htmx.py
├── TestPOSViews
│   ├── test_pos_page_requires_login
│   ├── test_pos_page_loads
│   ├── test_search_products
│   ├── test_search_products_minimum_chars
│   ├── test_add_to_cart
│   ├── test_remove_from_cart
│   ├── test_update_quantity
│   ├── test_apply_discount
│   ├── test_checkout
│   └── test_cancel_sale
```

### Executar Testes

```bash
# Todos
pytest backend/sales/tests_htmx.py -v

# Teste específico
pytest backend/sales/tests_htmx.py::TestPOSViews::test_add_to_cart -v

# Com coverage
pytest backend/sales/tests_htmx.py --cov=backend.sales --cov-report=html
```

---

## Estrutura de Dados

### Sale (Venda)
```python
class Sale(models.Model):
    sale_number          # Número único
    customer             # FK Customer (opcional)
    operator             # FK User (obrigatório)
    status               # pending, completed, canceled, refunded
    subtotal             # Decimal(10,2)
    discount_amount      # Decimal(10,2)
    discount_percentage  # Decimal(5,2)
    total                # Decimal(10,2)
    notes                # TextField
    created_at           # DateTime
    updated_at           # DateTime
```

### SaleItem (Item da Venda)
```python
class SaleItem(models.Model):
    sale                 # FK Sale
    product              # FK Product
    quantity             # Integer
    unit_price           # Decimal(10,2)
    discount_amount      # Decimal(10,2)
    discount_percentage  # Decimal(5,2)
    total                # Decimal(10,2)
```

### Payment (Pagamento)
```python
class Payment(models.Model):
    sale                 # FK Sale
    method               # cash, credit_card, debit_card, pix, transfer
    amount               # Decimal(10,2)
    reference            # CharField (número cartão, ID PIX, etc)
    status               # pending, completed, failed
    created_at           # DateTime
```

---

## Próximas Melhorias

### Curto Prazo
- [ ] Leitor de código de barras
- [ ] Devolução de produtos
- [ ] Nota fiscal eletrônica
- [ ] Múltiplos caixas simultâneos

### Médio Prazo
- [ ] WebSocket para atualização em tempo real
- [ ] Dashboard administrativo
- [ ] Relatórios avançados
- [ ] Integração com sistema de pagamento

### Longo Prazo
- [ ] App mobile
- [ ] Sincronização cloud
- [ ] IA para recomendação de produtos
- [ ] Integração com ERP

---

## Referências

- [HTMX Documentation](https://htmx.org/)
- [Django Documentation](https://docs.djangoproject.com/)
- [Bootstrap 5](https://getbootstrap.com/)
- [django-htmx](https://github.com/adamchainz/django-htmx)

---

**Desenvolvido com ❤️ por [Seu Nome/Time]**
