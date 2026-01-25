from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import AuditLog

def is_admin(user):
    """Verificar se o usuário é admin"""
    return user.is_superuser or user.is_staff

@login_required(login_url='login')
@user_passes_test(is_admin, login_url='pos')
def audit_log(request):
    """View para visualizar log de auditoria"""
    logs = AuditLog.objects.select_related('user', 'content_type').order_by('-timestamp')[:100]
    context = {'logs': logs}
    return render(request, 'audit/audit_log.html', context)

