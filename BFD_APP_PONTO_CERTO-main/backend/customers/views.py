from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Customer

@login_required(login_url='login')
def customer_list(request):
    """Lista todos os clientes"""
    customers = Customer.objects.all()
    context = {'customers': customers}
    return render(request, 'customers/customer_list.html', context)
