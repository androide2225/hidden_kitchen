from django.db import models
from django.db.models import UniqueConstraint
from django.db.models.functions import Lower


class Cliente(models.Model):
    nombre = models.CharField(max_length=120)
    email = models.EmailField(blank=True)
    telefono = models.CharField(max_length=30, blank=True)
    direccion = models.TextField(blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['nombre']
        constraints = [
            UniqueConstraint(Lower('nombre'), name='unique_cliente_nombre_ci'),
        ]

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Inventario(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='inventarios')
    cantidad = models.IntegerField(default=0)
    ubicacion = models.CharField(max_length=150, blank=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Inventarios'

    def __str__(self):
        return f'{self.producto.nombre}: {self.cantidad}'


class Pedido(models.Model):
    STATUS_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('en_preparacion', 'En preparación'),
        ('listo', 'Listo'),
    ]

    MENU_CHOICES = [
        ('menu_1', 'Menú 1: Pollo al ajillo, arroz y ensalada'),
        ('menu_2', 'Menú 2: Pescado a la plancha, papas y verduras'),
        ('menu_3', 'Menú 3: Lentejas guisadas, arroz integral y ensalada'),
        ('menu_4', 'Menú 4: Pasta al pesto, pan de ajo y ensalada'),
        ('menu_5', 'Menú 5: Tacos de carne, guacamole y frijoles'),
    ]

    cliente = models.CharField(max_length=100)
    telefono_cliente = models.CharField(max_length=30, blank=True)
    plato = models.CharField(max_length=20, choices=MENU_CHOICES, default='menu_1')
    observaciones = models.TextField(blank=True)
    estado = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendiente')
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.cliente} - {self.get_plato_display()}'
