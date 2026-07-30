from django.shortcuts import redirect, render

from .forms import ClienteForm, PedidoForm
from .models import Cliente, Inventario, Pedido, Producto


def home(request):
    pedidos = Pedido.objects.order_by('-fecha_creacion')[:8]

    if request.method == 'POST':
        form = PedidoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PedidoForm()

    return render(
        request,
        'pedidos/home.html',
        {
            'form': form,
            'pedidos': pedidos,
            'menu_options': Pedido.MENU_CHOICES,
        },
    )


def clientes(request):
    clientes = Cliente.objects.order_by('nombre')

    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('clientes')
    else:
        form = ClienteForm()

    return render(request, 'pedidos/clientes.html', {'clientes': clientes, 'form': form})


def productos(request):
    productos = Producto.objects.order_by('nombre')
    return render(request, 'pedidos/productos.html', {'productos': productos})


def inventario(request):
    inventario = Inventario.objects.select_related('producto').all().order_by('-actualizado')
    return render(request, 'pedidos/inventario.html', {'inventario': inventario})


def historial(request):
    pedidos = Pedido.objects.order_by('-fecha_creacion')
    return render(request, 'pedidos/historial.html', {'pedidos': pedidos})
