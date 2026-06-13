from django import forms
from .models import OperacionBancaria

class OperacionForm(forms.ModelForm):
    class Meta:
        model = OperacionBancaria
        fields = ['cliente', 'tipo_operacion', 'monto', 'agencia']
        widgets = {
            'cliente': forms.Select(attrs={'class': 'form-control'}),
            'tipo_operacion': forms.Select(attrs={'class': 'form-control'}),
            'monto': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0.00'}),
            'agencia': forms.Select(attrs={'class': 'form-control'}),
        }

    def clean_monto(self):
        monto = self.cleaned_data['monto']
        if monto <= 0:
            raise forms.ValidationError('El monto debe ser mayor que cero.')
        return monto
