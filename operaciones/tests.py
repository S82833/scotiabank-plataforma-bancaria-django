from django.test import TestCase
from clientes.models import Cliente
from .models import OperacionBancaria, Comprobante
from .services import registrar_operacion_con_comprobante

class OperacionComprobanteTest(TestCase):
    def setUp(self):
        self.cliente = Cliente.objects.create(
            nombres='Eva', apellidos='Diaz',
            documento_identidad='11223344', ingreso_mensual=1500)

    def test_registrar_operacion_emite_comprobante(self):
        op = OperacionBancaria(
            tipo_operacion=OperacionBancaria.Tipo.DEPOSITO,
            monto=500, cliente=self.cliente)
        comp = registrar_operacion_con_comprobante(op)
        self.assertIsNotNone(op.pk)
        self.assertEqual(Comprobante.objects.count(), 1)
        self.assertTrue(comp.numero_comprobante.startswith('E001-'))

    def test_numeracion_correlativa(self):
        for _ in range(3):
            op = OperacionBancaria(tipo_operacion=OperacionBancaria.Tipo.RETIRO,
                                   monto=100, cliente=self.cliente)
            registrar_operacion_con_comprobante(op)
        numeros = list(Comprobante.objects.values_list('numero_comprobante', flat=True))
        self.assertEqual(len(set(numeros)), 3)
