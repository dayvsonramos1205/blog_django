# PDV - Sistema Funcional com HTMX

## 🎯 Resumo da Implementação

A integração frontend-backend usando HTMX foi completamente implementada. O sistema de PDV agora funciona com interações dinâmicas sem necessidade de refresh de página.

## 🚀 Funcionalidades Implementadas

### 1. **Busca de Produtos**
- Campo de busca com debounce de 500ms
- Busca por nome, SKU ou código de barras
- Mínimo de 2 caracteres para disparar busca
- Exibe apenas produtos ativos com estoque disponível

### 2. **Carrinho de Compras**
- Adicionar produtos à venda pendente
- Atualizar quantidade dinamicamente
- Remover itens com confirmação
- Cálculo automático de totais

### 3. **Gerenciamento de Desconto**
- Aplicar desconto percentual à venda
- Validação de desconto (0-100%)
- Cálculo automático de valores com desconto

### 4. **Checkout**
- Seleção de forma de pagamento
- Processamento de venda
- Verificação de estoque
- Desconto automático de estoque
- Geração de comprovante

### 5. **Comprovante de Venda**
- Exibição em modal
- Opção de impressão
- Botão para nova venda

## 📁 Arquivos Criados/Modificados

### Views (`backend/sales/views.py`)
- `pos()` - Página principal do PDV
- `search_products()` - Busca produtos via HTMX
- `add_to_cart()` - Adiciona item ao carrinho
- `remove_from_cart()` - Remove item do carrinho
- `update_item_quantity()` - Atualiza quantidade
- `apply_discount()` - Aplica desconto à venda
- `checkout()` - Finaliza venda
- `cancel_sale()` - Cancela venda pendente
- `update_sale_totals()` - Atualiza totais

### URLs (`backend/sales/urls.py`)
- `/pos/` - Página principal
- `/api/search-products/` - Busca de produtos
- `/api/add-to-cart/` - Adicionar ao carrinho
- `/api/remove-from-cart/` - Remover do carrinho
- `/api/update-quantity/` - Atualizar quantidade
- `/api/apply-discount/` - Aplicar desconto
- `/api/checkout/` - Finalizar venda
- `/api/cancel-sale/` - Cancelar venda

### Templates
- **`pos.html`** - Página principal com HTMX
- **`product_list.html`** - Lista de produtos da busca
- **`cart_items.html`** - Itens do carrinho
- **`sale_summary.html`** - Resumo da venda
- **`receipt.html`** - Comprovante de venda

## 🔧 Atributos HTMX Utilizados

### Busca de Produtos
```html
hx-get="{% url 'backend.sales:search_products' %}"
hx-trigger="keyup changed delay:500ms"
hx-target="#product-list"
hx-swap="innerHTML"
```

### Adicionar ao Carrinho
```html
hx-post="{% url 'backend.sales:add_to_cart' %}"
hx-vals='{"product_id": product.id, "quantity": 1}'
hx-target="#cart-items"
hx-swap="innerHTML"
```

### Atualizar Quantidade
```html
hx-post="{% url 'backend.sales:update_quantity' %}"
hx-vals="js:{item_id: item.id, quantity: this.value}"
hx-trigger="change"
```

### Remover Item
```html
hx-post="{% url 'backend.sales:remove_from_cart' %}"
hx-vals='{"item_id": item.id}'
hx-confirm="Deseja remover este item?"
```

### Aplicar Desconto
```html
hx-post="{% url 'backend.sales:apply_discount' %}"
hx-trigger="change"
hx-vals='{"discount": this.value}'
```

### Checkout
```html
hx-post="{% url 'backend.sales:checkout' %}"
hx-vals="js:{payment_method: document.getElementById('payment-method').value}"
```

## 💻 Como Usar

### 1. **Iniciar o Sistema**
```bash
docker-compose up -d
# ou
python manage.py runserver
```

### 2. **Acessar o PDV**
- URL: `http://localhost:8000/pos/`
- Fazer login se necessário

### 3. **Buscar Produtos**
- Digite no campo de busca
- Selecione um produto da lista

### 4. **Gerenciar Carrinho**
- Ajuste quantidade com o input numérico
- Remova itens com o botão de lixeira
- Veja totais atualizados em tempo real

### 5. **Aplicar Desconto**
- Digite o percentual de desconto (0-100)
- Veja o valor atualizado automaticamente

### 6. **Finalizar Venda**
- Escolha a forma de pagamento
- Clique em "Finalizar Venda"
- Visualize o comprovante
- Imprima se necessário

## ⚙️ Dependências

### Python
- Django 6.0+
- django-htmx
- djangorestframework
- crispy-forms

### Frontend
- Bootstrap 5.3
- HTMX 1.9.10
- Font Awesome 6.4

## 🔐 Segurança

- Todas as views requerem autenticação
- Validação de permissões (operador)
- Proteção CSRF ativada
- Validação de dados no backend
- Confirmação em ações destrutivas

## 📊 Fluxo de Dados

```
Usuário digita na busca
    ↓
HTMX dispara GET com delay 500ms
    ↓
Backend busca produtos
    ↓
Retorna HTML com lista
    ↓
HTMX substitui #product-list
    ↓
Usuário clica em produto
    ↓
HTMX dispara POST add-to-cart
    ↓
Backend cria/atualiza SaleItem
    ↓
Retorna HTML do carrinho
    ↓
HTMX substitui #cart-items
    ↓
JavaScript atualiza estado do botão
```

## 🐛 Troubleshooting

### Carrinho não atualiza
- Verifique se HTMX está carregado (chrome DevTools)
- Verifique console para erros de AJAX

### Produtos não aparecem
- Certifique-se de ter produtos cadastrados
- Verifique estoque (current_stock > 0)
- Produtos devem estar com is_active=True

### Desconto não funciona
- Desconto deve estar entre 0-100%
- Venda deve ter itens no carrinho

## 🎨 Customizações Futuras

- [ ] Adicionar suporte a código de barras (scanner)
- [ ] Integrar com sistema de pagamento
- [ ] Relatórios de vendas
- [ ] Histórico de transações
- [ ] Devolução de produtos
- [ ] Nota fiscal eletrônica
- [ ] Multi-loja

## 📝 Notas

- Sistema usa localStorage para sessões temporárias
- Vendas pendentes são criadas automaticamente
- Estoque é decrementado apenas no checkout
- Comprovante pode ser impresso via Ctrl+P
