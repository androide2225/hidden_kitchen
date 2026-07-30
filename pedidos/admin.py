from django.contrib import admin

from .models import Cliente, Inventario, Pedido, Producto


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'email', 'telefono', 'fecha_creacion')
    search_fields = ('nombre', 'email', 'telefono')
    readonly_fields = ('fecha_creacion',)


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'activo', 'fecha_creacion')
    list_filter = ('activo',)
    search_fields = ('nombre', 'descripcion')
    readonly_fields = ('fecha_creacion',)


@admin.register(Inventario)
class InventarioAdmin(admin.ModelAdmin):
    list_display = ('producto', 'cantidad', 'ubicacion', 'actualizado')
    search_fields = ('producto__nombre', 'ubicacion')


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'get_plato_display', 'estado', 'fecha_creacion')
    list_filter = ('estado', 'plato')
    search_fields = ('cliente', 'observaciones')
    readonly_fields = ('fecha_creacion',)
