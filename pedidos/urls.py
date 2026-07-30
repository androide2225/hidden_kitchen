from django.urls import path

from .api import cliente_list, inventario_list, pedido_detail, pedido_list, producto_list
from .views import actualizar_estado_pedido, clientes, home, historial, inventario, productos

urlpatterns = [
    path('estado-pedido/', actualizar_estado_pedido, name='actualizar_estado_pedido'),
    path('api/pedidos/', pedido_list, name='api_pedidos'),
    path('api/pedidos/<int:pk>/', pedido_detail, name='api_pedido_detail'),
    path('api/clientes/', cliente_list, name='api_clientes'),
    path('api/productos/', producto_list, name='api_productos'),
    path('api/inventario/', inventario_list, name='api_inventario'),
    path('clientes/', clientes, name='clientes'),
    path('productos/', productos, name='productos'),
    path('inventario/', inventario, name='inventario'),
    path('historial/', historial, name='historial'),
    path('', home, name='home'),
]
