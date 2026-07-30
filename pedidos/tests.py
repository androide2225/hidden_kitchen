from django.test import TestCase
from django.urls import reverse

from .models import Pedido


class HistorialViewTests(TestCase):
    def test_can_update_pedido_state_from_historial(self):
        pedido = Pedido.objects.create(
            cliente='Ana',
            telefono_cliente='573001234567',
            plato='menu_1',
            observaciones='Sin cebolla',
            estado='pendiente',
        )

        response = self.client.post(
            reverse('historial'),
            {'pedido_id': pedido.id, 'estado': 'listo'},
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        pedido.refresh_from_db()
        self.assertEqual(pedido.estado, 'listo')
