from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, get_user_model
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.views import LoginView as DjangoLoginView
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import timedelta
from .forms import CustomUserCreationForm

User = get_user_model()

def is_admin(user):
    """Verificar se o usuário é admin (superusuário ou staff)"""
    return user.is_superuser or user.is_staff

def get_redirect_url_for_user(user):
    """
    Retorna a URL de redirecionamento baseado no perfil do usuário
    """
    if user.is_superuser or user.is_staff:
        # Admin vai para o dashboard administrativo
        return 'admin_dashboard'
    elif user.role:
        # Usuários com role específico
        role_name = user.role.name.lower()
        if role_name == 'gerente':
            return 'manager_dashboard'
        elif role_name == 'operador':
            return 'operador_dashboard'
        elif role_name == 'caixa':
            return 'caixa_dashboard'
        elif role_name == 'gerente de estoque' or role_name == 'gerente_estoque':
            return 'gerente_estoque_dashboard'
    
    # Default para PDV
    return 'operador_dashboard'

class CustomLoginView(DjangoLoginView):
    """View customizada de login que redireciona baseado no perfil"""
    template_name = 'login.html'
    
    def get_success_url(self):
        # Redirecionar para URL apropriada baseado no perfil
        redirect_name = get_redirect_url_for_user(self.request.user)
        # Se for um nome de app:view, usar reverse
        if ':' in redirect_name:
            return reverse(redirect_name)
        else:
            return reverse(redirect_name)

@login_required(login_url='login')
def dashboard_redirect(request):
    """Redireciona para o dashboard apropriado baseado no perfil"""
    redirect_name = get_redirect_url_for_user(request.user)
    if ':' in redirect_name:
        return redirect(reverse(redirect_name))
    else:
        return redirect(reverse(redirect_name))

@login_required(login_url='login')
def admin_dashboard(request):
    """Dashboard para administradores"""
    if not (request.user.is_superuser or request.user.is_staff):
        messages.error(request, '❌ Acesso negado. Você não tem permissão para acessar esta página.')
        return redirect('pos')
    
    from backend.sales.models import Sale
    from backend.products.models import Product
    
    today = timezone.now().date()
    
    context = {
        'total_sales_today': Sale.objects.filter(created_at__date=today).aggregate(Sum('total'))['total__sum'] or 0,
        'total_sales_count': Sale.objects.filter(created_at__date=today).count(),
        'total_products': Product.objects.count(),
        'low_stock_products': Product.objects.filter(current_stock__lt=10).count(),
    }
    
    return render(request, 'core/admin_dashboard.html', context)

@login_required(login_url='login')
def manager_dashboard(request):
    """Dashboard para gerentes"""
    if not (request.user.role and request.user.role.name.lower() == 'gerente') and not (request.user.is_superuser or request.user.is_staff):
        messages.error(request, '❌ Acesso negado. Você não tem permissão para acessar esta página.')
        return redirect('pos')
    
    from backend.sales.models import Sale
    
    today = timezone.now().date()
    week_ago = today - timedelta(days=7)
    
    context = {
        'sales_today': Sale.objects.filter(created_at__date=today),
        'sales_week': Sale.objects.filter(created_at__date__gte=week_ago),
        'total_today': Sale.objects.filter(created_at__date=today).aggregate(Sum('total'))['total__sum'] or 0,
        'total_week': Sale.objects.filter(created_at__date__gte=week_ago).aggregate(Sum('total'))['total__sum'] or 0,
    }
    
    return render(request, 'core/manager_dashboard.html', context)

@login_required(login_url='login')
@user_passes_test(is_admin, login_url='pos')
@require_http_methods(["GET", "POST"])
def register(request):
    """View para registro de novo usuário (apenas admin)"""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'✅ Usuário {user.username} criado com sucesso!')
            return redirect('register')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CustomUserCreationForm()
    
    context = {'form': form}
    return render(request, 'register.html', context)

@login_required(login_url='login')
def caixa_dashboard(request):
    """Dashboard para caixas - mostra transações do dia"""
    if not (request.user.role and request.user.role.name.lower() == 'caixa'):
        messages.error(request, '❌ Acesso negado. Você não tem permissão para acessar esta página.')
        return redirect('operador_dashboard')
    
    from backend.sales.models import Sale
    
    today = timezone.now().date()
    sales = Sale.objects.filter(created_at__date=today).order_by('-created_at')
    
    total_sales = sales.aggregate(Sum('total'))['total__sum'] or 0
    transaction_count = sales.count()
    ticket_medio = total_sales / transaction_count if transaction_count > 0 else 0
    
    context = {
        'total_sales': total_sales,
        'transaction_count': transaction_count,
        'ticket_medio': ticket_medio,
        'sales': sales[:10],  # Últimas 10 transações
    }
    
    return render(request, 'core/caixa_dashboard.html', context)

@login_required(login_url='login')
def operador_dashboard(request):
    """Dashboard para operadores - mostra PDV"""
    if not (request.user.role and (request.user.role.name.lower() == 'operador' or request.user.role.name.lower() == 'caixa')):
        messages.error(request, '❌ Acesso negado. Você não tem permissão para acessar esta página.')
        return redirect('admin_dashboard')
    
    from backend.products.models import Product
    
    # Produtos em destaque (maiores estoques)
    products = Product.objects.filter(is_active=True, current_stock__gt=0).order_by('-current_stock')[:10]
    
    context = {
        'total_products': Product.objects.filter(is_active=True).count(),
        'products_available': products,
        'low_stock': Product.objects.filter(current_stock__lte=10, is_active=True).count(),
    }
    
    return render(request, 'core/operador_dashboard.html', context)

@login_required(login_url='login')
def gerente_estoque_dashboard(request):
    """Dashboard para gerentes de estoque - mostra movimentações e alertas"""
    role_name = request.user.role.name.lower() if request.user.role else ''
    if not (request.user.role and (role_name == 'gerente de estoque' or role_name == 'gerente_estoque')):
        messages.error(request, '❌ Acesso negado. Você não tem permissão para acessar esta página.')
        return redirect('operador_dashboard')
    
    from backend.products.models import Product
    from backend.inventory.models import StockMovement
    
    # Produtos com estoque baixo
    low_stock = Product.objects.filter(current_stock__lte=10, is_active=True).count()
    out_of_stock = Product.objects.filter(current_stock=0, is_active=True).count()
    
    # Movimentações recentes
    today = timezone.now().date()
    movements = StockMovement.objects.filter(created_at__date=today).order_by('-created_at')[:10]
    
    context = {
        'low_stock': low_stock,
        'out_of_stock': out_of_stock,
        'total_products': Product.objects.filter(is_active=True).count(),
        'movements_today': movements.count(),
        'recent_movements': movements,
    }
    
    return render(request, 'core/gerente_estoque_dashboard.html', context)

