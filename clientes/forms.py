from django import forms
from .models import Cliente

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nombres', 'apellidos', 'documento_identidad', 'correo',
                  'telefono', 'ingreso_mensual', 'direccion']
        widgets = {
            'nombres': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ingrese nombres'}),
            'apellidos': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ingrese apellidos'}),
            'documento_identidad': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'DNI / CE'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@dominio.com'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+51 ...'}),
            'ingreso_mensual': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0.00'}),
            'direccion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Av. / Calle ...'}),
        }

    def clean_documento_identidad(self):
        doc = self.cleaned_data['documento_identidad'].strip()
        if not doc.isdigit():
            raise forms.ValidationError('El documento debe contener solo números.')
        if len(doc) < 8:
            raise forms.ValidationError('El documento debe tener al menos 8 dígitos.')
        return doc
