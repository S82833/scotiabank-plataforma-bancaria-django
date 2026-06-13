from django import forms
from .models import SolicitudProducto

class SolicitudProductoForm(forms.ModelForm):
    class Meta:
        model = SolicitudProducto
        fields = ['cliente', 'tipo_producto', 'monto_solicitado', 'plazo_meses', 'motivo']
        widgets = {
            'cliente': forms.Select(attrs={'class': 'form-control'}),
            'tipo_producto': forms.Select(attrs={'class': 'form-control'}),
            'monto_solicitado': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0.00'}),
            'plazo_meses': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '12'}),
            'motivo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '...'}),
        }

    def clean_monto_solicitado(self):
        monto = self.cleaned_data['monto_solicitado']
        if monto <= 0:
            raise forms.ValidationError('El monto debe ser mayor que cero.')
        return monto
