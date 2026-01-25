from django import forms
from .models import StockMovement

class StockMovementForm(forms.Form):
    """Formulário para movimentação de estoque"""
    
    MOVEMENT_CHOICES = [
        ('in', '➕ Entrada (Compra/Devolução)'),
        ('out', '➖ Saída (Venda/Uso)'),
        ('adjustment', '🔧 Ajuste de Estoque'),
        ('loss', '❌ Perda'),
        ('return', '↩️ Devolução'),
    ]
    
    product_id = forms.IntegerField(
        widget=forms.Select(attrs={
            'class': 'form-select',
        }),
        label='Produto'
    )
    
    movement_type = forms.ChoiceField(
        choices=MOVEMENT_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-select',
        }),
        label='Tipo de Movimentação'
    )
    
    quantity = forms.IntegerField(
        min_value=1,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Quantidade',
            'min': '1',
        }),
        label='Quantidade'
    )
    
    reason = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'Motivo da movimentação (opcional)',
        }),
        label='Motivo'
    )
