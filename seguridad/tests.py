from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Auditoria

class LoginAuditoriaTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('analista', password='Clave12345')

    def test_login_exitoso_registra_auditoria(self):
        resp = self.client.post(reverse('seguridad:login'),
                                {'username': 'analista', 'password': 'Clave12345'})
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(Auditoria.objects.filter(accion='Inicio de sesión').exists())

    def test_dashboard_requiere_login(self):
        resp = self.client.get(reverse('gerencial:dashboard'))
        self.assertEqual(resp.status_code, 302)
        self.assertIn('/seguridad/login/', resp.url)
