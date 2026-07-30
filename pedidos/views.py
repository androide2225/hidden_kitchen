from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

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


@require_POST
def actualizar_estado_pedido(request):
    pedido_id = request.POST.get('pedido_id')
    nuevo_estado = request.POST.get('estado')

    if not pedido_id or not nuevo_estado:
        return redirect('historial')

    try:
        pedido = Pedido.objects.get(pk=pedido_id)
    except Pedido.DoesNotExist:
        return redirect('historial')

    if nuevo_estado in dict(Pedido.STATUS_CHOICES):
        pedido.estado = nuevo_estado
        pedido.save()

    return redirect('historial')


def historial(request):
    if request.method == 'POST':
        return actualizar_estado_pedido(request)

    pedidos = Pedido.objects.order_by('-fecha_creacion')
    return render(
        request,
        'pedidos/historial.html',
        {
            'pedidos': pedidos,
            'status_choices': Pedido.STATUS_CHOICES,
        },
    )
