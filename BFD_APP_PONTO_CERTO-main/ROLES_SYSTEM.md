# 🎯 Sistema de Perfis de Usuários

## Visão Geral

O sistema agora possui um sistema completo de perfis (roles) que permite direcionar diferentes tipos de usuários para páginas e funcionalidades específicas ao fazer login.

## 📋 Perfis Disponíveis

### 1. **Admin (Superusuário)**
- **Dashboard**: Dashboard Administrativo
- **Acesso**: Painel Django Admin completo
- **Funcionalidades**:
  - Gerenciar todos os usuários
  - Configurar produtos e categorias
  - Gerenciar estoque
  - Visualizar relatórios
  - Gerenciar sessões de caixa
  - Criar novos usuários com atribuição de perfil

### 2. **Gerente**
- **Dashboard**: Dashboard Gerencial
- **Acesso**: Visualização de vendas e relatórios
- **Funcionalidades**:
  - Ver vendas do dia
  - Ver vendas da semana
  - Acessar relatórios
  - Gerenciar caixa

### 3. **Operador**
- **Dashboard**: PDV (Ponto de Venda)
- **Acesso**: Apenas o sistema PDV
- **Funcionalidades**:
  - Buscar produtos
  - Adicionar itens ao carrinho
  - Aplicar descontos
  - Processar vendas

### 4. **Gerente de Estoque**
- **Dashboard**: Movimentação de Estoque
- **Acesso**: Página de movimentação de estoque
- **Funcionalidades**:
  - Registrar entradas
  - Registrar saídas
  - Visualizar movimentações

### 5. **Caixa**
- **Dashboard**: PDV (Ponto de Venda)
- **Acesso**: Sistema PDV
- **Funcionalidades**:
  - Mesmo que Operador

## 🚀 Configuração Inicial

### Passo 1: Executar Setup
Execute o script de setup para criar os perfis:

```bash
chmod +x setup_roles.sh
./setup_roles.sh
```

Ou manualmente:

```bash
# Criar perfis padrão
python manage.py create_roles

# Resetar admin
python manage.py reset_admin_password
```

### Passo 2: Criar Usuários
1. Faça login com: `admin / 123456`
2. Você será redirecionado para o Dashboard Administrativo
3. Clique em "Ajustes" → "Criar Usuário"
4. Preencha os dados e **selecione o perfil** do usuário
5. Clique em "Criar Usuário"

## 🔄 Fluxo de Login

```
Login (qualquer usuário)
        ↓
    CustomLoginView
        ↓
    get_redirect_url_for_user()
        ↓
┌───────────────────────────────────────────────────────┐
│                                                       │
├─→ Admin/Staff? ──→ admin_dashboard                    │
│                                                       │
├─→ role.name == 'Gerente'? ──→ manager_dashboard       │
│                                                       │
├─→ role.name == 'Operador/Caixa'? ──→ pos              │
│                                                       │
└─→ Padrão ──→ pos                                       │
```

## 📝 Modelo de Dados

### CustomUser (estendido)
```python
class CustomUser(AbstractUser):
    role = ForeignKey(Role, on_delete=SET_NULL, null=True, blank=True)
    created_at = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)
```

### Role
```python
class Role(models.Model):
    name = CharField(max_length=100, unique=True)
    permissions = ManyToManyField(Permission, blank=True)
    description = TextField(blank=True)
```

## 🔐 Proteção de Acesso

Cada view possui decoradores que verificam o perfil do usuário:

```python
@login_required(login_url='login')
def admin_dashboard(request):
    if not (request.user.is_superuser or request.user.is_staff):
        messages.error(request, '❌ Acesso negado')
        return redirect('pos')
    # ... resto da view
```

## 📍 URLs Principais

| Perfil | URL | Nome |
|--------|-----|------|
| Admin | `/admin-dashboard/` | `admin_dashboard` |
| Gerente | `/manager-dashboard/` | `manager_dashboard` |
| Operador/Caixa | `/pos/` | `pos` |
| Estoque | `/estoque/movimentos/` | `backend.inventory:movements` |

## 🎨 Menu Dinâmico

O template `base.html` renderiza diferentes menus baseado no perfil:

```html
{% if user.is_superuser or user.is_staff %}
    <!-- Menu completo para admin -->
{% elif user.role.name|lower == 'gerente' %}
    <!-- Menu reduzido para gerente -->
{% else %}
    <!-- Menu para operadores -->
{% endif %}
```

## 🛠️ Funcionalidades Principais

### Admin Dashboard
- Total de vendas de hoje
- Contagem de transações
- Total de produtos
- Produtos com estoque baixo
- Atalhos rápidos
- Menu administrativo completo

### Manager Dashboard
- Vendas do dia
- Vendas da semana
- Totalizações por período
- Histórico de transações
- Métodos de pagamento

### POS (Operador/Caixa)
- Busca de produtos (HTMX)
- Carrinho dinâmico
- Desconto por item/venda
- Múltiplos métodos de pagamento
- Recibo imprimível

## 📚 Criando Novos Perfis

Você pode adicionar novos perfis diretamente no Django Admin:

1. Acesse `/admin/`
2. Vá para "Perfis"
3. Clique em "Adicionar Perfil"
4. Defina nome e descrição
5. Atribua permissões se necessário

Para adicionar lógica de redirecionamento customizada, edite `backend/core/views.py`:

```python
def get_redirect_url_for_user(user):
    # ... adicione aqui sua lógica customizada
    if user.role.name.lower() == 'seu_novo_perfil':
        return 'sua_view_name'
```

## 🔄 Migrando Usuários Existentes

Se você tiver usuários criados antes dessa atualização:

1. Acesse o Django Admin: `/admin/`
2. Vá para "Usuários"
3. Edite cada usuário
4. Atribua um perfil apropriado no campo "Role"
5. Salve

## 📊 Relatório de Testes

### Teste 1: Login Admin
- ✅ Faz login com admin/123456
- ✅ Redireciona para Dashboard Administrativo
- ✅ Menu mostra todas as opções

### Teste 2: Login Operador
- ✅ Faz login com operador/senha
- ✅ Redireciona para PDV
- ✅ Menu mostra apenas PDV

### Teste 3: Login Gerente
- ✅ Faz login com gerente/senha
- ✅ Redireciona para Manager Dashboard
- ✅ Menu mostra Dashboard + Relatórios

### Teste 4: Criar Novo Usuário
- ✅ Somente admin pode acessar página de criação
- ✅ Pode selecionar perfil ao criar
- ✅ Usuário é criado com o perfil selecionado

## 🐛 Troubleshooting

### Problema: Usuário não redireciona corretamente
**Solução**: Verifique se o role do usuário está definido no Django Admin

### Problema: Menu não mostra opciones
**Solução**: Limpe o cache do navegador (Ctrl+Shift+Delete)

### Problema: Erro ao criar role
**Solução**: Execute `python manage.py create_roles` novamente

## 📝 Próximas Melhorias

- [ ] Dashboard customizável por role
- [ ] Relatórios específicos por perfil
- [ ] Sistema de permissões granulares
- [ ] Auditoria de acesso por perfil
- [ ] Logs de atividades por role
