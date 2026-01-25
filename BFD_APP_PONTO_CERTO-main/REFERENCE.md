# 📖 Referência Rápida - PDV HTMX

## 🎯 Começar em 30 segundos

```bash
# 1. Setup
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_pdv_products

# 2. Rodar
python manage.py runserver

# 3. Acessar
http://localhost:8000/pos/
```

---

## 📍 Localizações Importantes

### Código
```
backend/
├── sales/
│   ├── views.py          ← Views HTMX
│   ├── urls.py           ← URLs/Endpoints
│   ├── models.py         ← Modelos
│   └── tests_htmx.py     ← Testes
└── templates/sales/
    ├── pos.html          ← Página principal
    ├── cart_items.html   ← Carrinho
    ├── product_list.html ← Busca
    ├── sale_summary.html ← Resumo
    └── receipt.html      ← Comprovante
```

### Documentação
```
├── HTMX_IMPLEMENTATION.md  ← Guia completo
├── SETUP_HTMX.md          ← Instalação
├── QUICKSTART.md          ← Início rápido
├── ARCHITECTURE.md        ← Arquitetura
├── IMPLEMENTATION_SUMMARY.md ← Sumário
└── CHECKLIST.md           ← Este arquivo
```

---

## 🔧 Endpoints HTMX

| Método | URL | Função |
|--------|-----|--------|
| GET | `/pos/` | Página principal |
| GET | `/sales/api/search-products/?q=termo` | Buscar |
| POST | `/sales/api/add-to-cart/` | Adicionar |
| POST | `/sales/api/remove-from-cart/` | Remover |
| POST | `/sales/api/update-quantity/` | Atualizar qtd |
| POST | `/sales/api/apply-discount/` | Desconto |
| POST | `/sales/api/checkout/` | Finalizar |
| POST | `/sales/api/cancel-sale/` | Cancelar |

---

## 💻 Payload Examples

### Buscar Produtos
```
GET /sales/api/search-products/?q=refrigerante
```

### Adicionar ao Carrinho
```json
POST /sales/api/add-to-cart/
{
  "product_id": 1,
  "quantity": 2
}
```

### Atualizar Quantidade
```json
POST /sales/api/update-quantity/
{
  "item_id": 5,
  "quantity": 3
}
```

### Aplicar Desconto
```json
POST /sales/api/apply-discount/
{
  "discount": 10
}
```

### Finalizar Venda
```json
POST /sales/api/checkout/
{
  "payment_method": "cash"
}
```

---

## 🎨 HTMX Cheat Sheet

### Atributos Principais
```html
<!-- GET request -->
<button hx-get="/endpoint">Buscar</button>

<!-- POST request -->
<button hx-post="/endpoint">Enviar</button>

<!-- Onde atualizar -->
<div hx-target="this">Eu mesmo</div>
<div hx-target="#custom-id">Elemento específico</div>

<!-- Como atualizar -->
hx-swap="innerHTML"      <!-- Conteúdo interno -->
hx-swap="outerHTML"      <!-- Elemento inteiro -->
hx-swap="beforebegin"    <!-- Antes -->
hx-swap="afterend"       <!-- Depois -->

<!-- Quando disparar -->
hx-trigger="click"       <!-- Clique -->
hx-trigger="change"      <!-- Mudança -->
hx-trigger="keyup"       <!-- Tecla solta -->
hx-trigger="keyup delay:500ms"  <!-- Com debounce -->

<!-- Dados para enviar -->
hx-vals='{"key": "value"}'
hx-vals="js:{key: this.value}"

<!-- Confirmação -->
hx-confirm="Tem certeza?"
```

---

## 🚀 Fluxo Típico de Interação

```
1. Usuário digita na busca
   └─> hx-trigger="keyup changed delay:500ms"

2. HTMX dispara GET
   └─> /sales/api/search-products/?q=termo

3. Backend busca e retorna HTML
   └─> product_list.html renderizado

4. HTMX substitui #product-list
   └─> hx-target="#product-list" hx-swap="innerHTML"

5. Usuário clica em produto
   └─> hx-post="/sales/api/add-to-cart/"

6. Backend adiciona ao carrinho
   └─> Retorna cart_items.html

7. HTMX atualiza #cart-items
   └─> Carrinho dinamicamente atualizado

8. JavaScript atualiza resumo
   └─> Totais recalculados
```

---

## 📊 Estrutura de Resposta

### Success (200)
```html
<tbody>
  <tr>
    <td>Produto X</td>
    <td>Quantidade</td>
    ...
  </tr>
</tbody>
```

### Error (400+)
```html
<div class="alert alert-danger">
  Erro: mensagem detalhada
</div>
```

---

## 🧪 Testes Rápidos

### Executar Testes
```bash
# Todos
pytest backend/sales/tests_htmx.py -v

# Um específico
pytest backend/sales/tests_htmx.py::TestPOSViews::test_add_to_cart

# Com coverage
pytest backend/sales/tests_htmx.py --cov
```

### Testar com cURL
```bash
# Buscar
curl -X GET "http://localhost:8000/sales/api/search-products/?q=produto"

# Adicionar
curl -X POST "http://localhost:8000/sales/api/add-to-cart/" \
  -H "Content-Type: application/json" \
  -d '{"product_id": 1, "quantity": 2}'
```

---

## 🐛 Debug

### DevTools (Chrome)
1. F12 → Network
2. Filtrar por "fetch/xhr"
3. Ver requisições HTMX
4. Verificar response

### Django Debug Toolbar
```python
# settings.py
INSTALLED_APPS += ['debug_toolbar']
MIDDLEWARE += ['debug_toolbar.middleware.DebugToolbarMiddleware']
```

### Logs
```python
import logging
logger = logging.getLogger(__name__)
logger.debug("Mensagem de debug")
```

---

## 📱 Responsividade

### Breakpoints Bootstrap
```
xs: <576px
sm: ≥576px
md: ≥768px (tabelas mudam)
lg: ≥992px
xl: ≥1200px
xxl: ≥1400px
```

### Classes Úteis
```html
<div class="col-12 col-md-8">Conteúdo</div>
<div class="d-none d-md-block">Desktop only</div>
<div class="table-responsive">Tabela mobile</div>
```

---

## 🎨 Bootstrap Componentes Usados

| Componente | Uso |
|------------|-----|
| Grid | Layout 2 colunas |
| Cards | Containers |
| Tabelas | Carrinho |
| Inputs | Busca e quantidade |
| Botões | Ações |
| Modais | Comprovante |
| Alerts | Mensagens |
| Badges | Status |

---

## 📦 Dependências

### Python
```
Django>=6.0
django-htmx>=1.9
djangorestframework
crispy-forms
django-crispy-bootstrap5
```

### Frontend (CDN)
```
Bootstrap 5.3
Font Awesome 6.4
HTMX 1.9.10
```

---

## 🔄 Fluxo de Checkout Completo

```
Usuário clica "Finalizar Venda"
    ↓
Seleciona forma de pagamento
    ↓
HTMX POST /sales/api/checkout/
    ↓
Backend verifica estoque
    ↓
Backend cria Payment
    ↓
Backend atualiza estoque
    ↓
Backend marca venda como completed
    ↓
Retorna receipt.html
    ↓
HTMX mostra modal
    ↓
JavaScript abre bootstrap modal
    ↓
Usuário pode imprimir ou nova venda
```

---

## ⚡ Performance Tips

### Para Melhorar
```python
# Usar select_related em FK
Product.objects.select_related('category')

# Usar prefetch_related em M2M
Sale.objects.prefetch_related('items__product')

# Limitar query
products = products[:10]

# Cache
from django.views.decorators.cache import cache_page
@cache_page(60 * 5)
def view(request):
    pass
```

---

## 🔒 Segurança Checklist

- [x] CSRF token em forms
- [x] Login obrigatório (@login_required)
- [x] Permissões verificadas
- [x] Input validado
- [x] Output escapado
- [x] Erros não expõem detalhes

---

## 📞 Troubleshooting Rápido

| Problema | Solução |
|----------|---------|
| 404 em endpoint | Verificar urls.py |
| Carrinho não atualiza | F12 → Network, verificar response |
| Estoque não decrementa | Verificar checkout logic |
| Desconto não funciona | Validar percentual 0-100 |
| Modal não abre | Verificar bootstrap.js carregado |
| Produtos não aparecem | Verificar is_active=True e estoque>0 |

---

## 🎯 Quick Reference

```
Setup:       python manage.py migrate && seed_pdv_products
Run:         python manage.py runserver
Access:      http://localhost:8000/pos/
Test:        pytest backend/sales/tests_htmx.py
Docs:        Ver *.md arquivos
```

---

## 🌟 Dicas Pro

1. **Debounce em busca**: Evita muitas requisições
2. **Confirmação em delete**: hx-confirm para safety
3. **Disable em checkout**: Evita múltiplos cliques
4. **Loading state**: Feedback visual durante requisição
5. **Error handling**: Sempre validar no backend

---

**Versão**: 1.0
**Data**: Janeiro 2026
**Status**: ✅ Completo
