from decimal import Decimal
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

from seguridad.models import Perfil
from clientes.models import Cliente
from productos.models import SolicitudProducto
from operaciones.models import Agencia, OperacionBancaria
from operaciones.services import registrar_operacion_con_comprobante

class Command(BaseCommand):
    help = 'Carga datos de prueba (clientes, agencias, solicitudes y operaciones).'

    def handle(self, *args, **options):

        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@scotiabank.pe', 'Admin12345')
            self.stdout.write(self.style.SUCCESS('Superusuario creado: admin / Admin12345'))

        Perfil.objects.get_or_create(nombre_perfil='Administrador',
                                     defaults={'privilegios': '*'})
        Perfil.objects.get_or_create(nombre_perfil='Analista Comercial',
                                     defaults={'privilegios': 'clientes.*, productos.evaluar'})

        ag_data = [('Agencia Lima Centro', 'Lima', 'Lima'),
                   ('Agencia Miraflores', 'Miraflores', 'Lima'),
                   ('Agencia Arequipa', 'Arequipa', 'Sur')]
        agencias = []
        for nom, ubi, reg in ag_data:
            a, _ = Agencia.objects.get_or_create(nombre_agencia=nom,
                                                 defaults={'ubicacion': ubi, 'region': reg})
            agencias.append(a)

        cli_data = [('Ana', 'Torres', '40111222', 'ana@correo.com', 3500),
                    ('Luis', 'Ramos', '40333444', 'luis@correo.com', 2000),
                    ('Eva', 'Diaz', '40555666', 'eva@correo.com', 5200)]
        clientes = []
        for nom, ape, doc, mail, ing in cli_data:
            c, _ = Cliente.objects.get_or_create(
                documento_identidad=doc,
                defaults={'nombres': nom, 'apellidos': ape, 'correo': mail,
                          'ingreso_mensual': Decimal(ing)})
            clientes.append(c)

        if SolicitudProducto.objects.count() == 0:
            s1 = SolicitudProducto.objects.create(
                tipo_producto=SolicitudProducto.Tipo.PRESTAMO,
                monto_solicitado=Decimal('15000'), cliente=clientes[0])
            s1.evaluar()
            SolicitudProducto.objects.create(
                tipo_producto=SolicitudProducto.Tipo.TARJETA,
                monto_solicitado=Decimal('8000'), cliente=clientes[1])

        if OperacionBancaria.objects.count() == 0:
            datos = [(clientes[0], OperacionBancaria.Tipo.DEPOSITO, 1200, agencias[0]),
                     (clientes[0], OperacionBancaria.Tipo.RETIRO, 300, agencias[0]),
                     (clientes[1], OperacionBancaria.Tipo.TRANSFERENCIA, 800, agencias[1]),
                     (clientes[2], OperacionBancaria.Tipo.PAGO, 150, agencias[2]),
                     (clientes[2], OperacionBancaria.Tipo.DEPOSITO, 2000, agencias[0])]
            for cli, tipo, monto, ag in datos:
                op = OperacionBancaria(cliente=cli, tipo_operacion=tipo,
                                       monto=Decimal(monto), agencia=ag)
                registrar_operacion_con_comprobante(op)

        self.stdout.write(self.style.SUCCESS('Datos de prueba cargados correctamente.'))
