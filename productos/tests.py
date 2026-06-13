from django.test import TestCase
from clientes.models import Cliente
from .models import SolicitudProducto

class EvaluacionCrediticiaTest(TestCase):
    def setUp(self):
        self.cliente = Cliente.objects.create(
            nombres='Luis', apellidos='Ramos',
            documento_identidad='87654321', ingreso_mensual=2000)

    def test_solicitud_aprobada_dentro_de_capacidad(self):
        s = SolicitudProducto.objects.create(
            tipo_producto=SolicitudProducto.Tipo.PRESTAMO,
            monto_solicitado=20000, cliente=self.cliente)
        s.evaluar()
        self.assertEqual(s.estado, SolicitudProducto.Estado.APROBADO)

    def test_solicitud_rechazada_excede_capacidad(self):
        s = SolicitudProducto.objects.create(
            tipo_producto=SolicitudProducto.Tipo.PRESTAMO,
            monto_solicitado=50000, cliente=self.cliente)
        s.evaluar()
        self.assertEqual(s.estado, SolicitudProducto.Estado.RECHAZADO)

    def test_cliente_inactivo_es_rechazado(self):
        self.cliente.activo = False
        self.cliente.save()
        s = SolicitudProducto.objects.create(
            tipo_producto=SolicitudProducto.Tipo.TARJETA,
            monto_solicitado=1000, cliente=self.cliente)
        s.evaluar()
        self.assertEqual(s.estado, SolicitudProducto.Estado.RECHAZADO)
