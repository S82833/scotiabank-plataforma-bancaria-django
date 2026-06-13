from django.test import TestCase
from .models import Cliente
from .forms import ClienteForm

class ClienteModelTest(TestCase):
    def test_crear_cliente(self):
        c = Cliente.objects.create(
            nombres='Ana', apellidos='Torres',
            documento_identidad='12345678', ingreso_mensual=3000)
        self.assertEqual(str(c), 'Torres, Ana (12345678)')
        self.assertEqual(c.nombre_completo, 'Ana Torres')

    def test_form_documento_invalido(self):
        form = ClienteForm(data={'nombres': 'Ana', 'apellidos': 'Torres',
                                 'documento_identidad': 'ABC', 'ingreso_mensual': 1000})
        self.assertFalse(form.is_valid())
        self.assertIn('documento_identidad', form.errors)

    def test_form_documento_valido(self):
        form = ClienteForm(data={'nombres': 'Ana', 'apellidos': 'Torres',
                                 'documento_identidad': '12345678', 'correo': 'a@x.com',
                                 'telefono': '999', 'ingreso_mensual': 1000, 'direccion': 'Av X'})
        self.assertTrue(form.is_valid(), form.errors)
