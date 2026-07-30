import json

from django.http import Http404, HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import Cliente, Inventario, Pedido, Producto


def serialize_pedido(pedido):
    return {
        'id': pedido.id,
        'cliente': pedido.cliente,
        'telefono_cliente': pedido.telefono_cliente,
        'plato': pedido.get_plato_display(),
        'observaciones': pedido.observaciones,
        'estado': pedido.estado,
        'fecha_creacion': pedido.fecha_creacion.isoformat(),
    }


def serialize_cliente(cliente):
    return {
        'id': cliente.id,
        'nombre': cliente.nombre,
        'email': cliente.email,
        'telefono': cliente.telefono,
        'direccion': cliente.direccion,
        'fecha_creacion': cliente.fecha_creacion.isoformat(),
    }


def serialize_producto(producto):
    return {
        'id': producto.id,
        'nombre': producto.nombre,
        'descripcion': producto.descripcion,
        'precio': float(producto.precio),
        'activo': producto.activo,
        'fecha_creacion': producto.fecha_creacion.isoformat(),
    }


def serialize_inventario(item):
    return {
        'id': item.id,
        'producto': item.producto.nombre,
        'cantidad': item.cantidad,
        'ubicacion': item.ubicacion,
        'actualizado': item.actualizado.isoformat(),
    }


@csrf_exempt
def pedido_list(request):
    if request.method == 'POST':
        try:
            payload = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'JSON inválido'}, status=400)

        pedido = Pedido.objects.create(
            cliente=payload.get('cliente', ''),
            telefono_cliente=payload.get('telefono_cliente', ''),
            plato=payload.get('plato', 'menu_1'),
            observaciones=payload.get('observaciones', ''),
            estado=payload.get('estado', 'pendiente'),
        )
        return JsonResponse(serialize_pedido(pedido), status=201)

    pedidos = Pedido.objects.order_by('-fecha_creacion')
    data = [serialize_pedido(p) for p in pedidos]
    return JsonResponse(data, safe=False)


@csrf_exempt
def pedido_detail(request, pk):
    try:
        pedido = Pedido.objects.get(pk=pk)
    except Pedido.DoesNotExist:
        raise Http404('Pedido no encontrado')

    if request.method == 'GET':
        return JsonResponse(serialize_pedido(pedido))

    if request.method == 'PUT':
        try:
            payload = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'JSON inválido'}, status=400)

        pedido.estado = payload.get('estado', pedido.estado)
        pedido.observaciones = payload.get('observaciones', pedido.observaciones)
        pedido.save()
        return JsonResponse(serialize_pedido(pedido))

    return HttpResponse(status=405)


@csrf_exempt
def cliente_list(request):
    if request.method == 'POST':
        try:
            payload = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'JSON inválido'}, status=400)

        nombre = payload.get('nombre', '').strip()
        if Cliente.objects.filter(nombre__iexact=nombre).exists():
            return JsonResponse({'error': 'Ya existe un cliente con ese nombre.'}, status=400)

        cliente = Cliente.objects.create(
            nombre=nombre,
            email=payload.get('email', ''),
            telefono=payload.get('telefono', ''),
            direccion=payload.get('direccion', ''),
        )
        return JsonResponse(serialize_cliente(cliente), status=201)

    query = request.GET.get('q', '').strip()
    if query:
        clientes = Cliente.objects.filter(nombre__icontains=query).order_by('nombre')
    else:
        clientes = Cliente.objects.order_by('nombre')
    data = [serialize_cliente(c) for c in clientes]
    return JsonResponse(data, safe=False)


@csrf_exempt
def producto_list(request):
    if request.method == 'POST':
        try:
            payload = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'JSON inválido'}, status=400)

        producto = Producto.objects.create(
            nombre=payload.get('nombre', ''),
            descripcion=payload.get('descripcion', ''),
            precio=payload.get('precio', 0),
            activo=payload.get('activo', True),
        )
        return JsonResponse(serialize_producto(producto), status=201)

    productos = Producto.objects.filter(activo=True).order_by('nombre')
    data = [serialize_producto(p) for p in productos]
    return JsonResponse(data, safe=False)


@csrf_exempt
def inventario_list(request):
    if request.method == 'POST':
        try:
            payload = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'JSON inválido'}, status=400)

        producto_id = payload.get('producto_id')
        if not producto_id:
            return JsonResponse({'error': 'producto_id es requerido'}, status=400)

        try:
            producto = Producto.objects.get(id=producto_id)
        except Producto.DoesNotExist:
            return JsonResponse({'error': 'Producto no encontrado'}, status=404)

        item = Inventario.objects.create(
            producto=producto,
            cantidad=payload.get('cantidad', 0),
            ubicacion=payload.get('ubicacion', ''),
        )
        return JsonResponse(serialize_inventario(item), status=201)

    inventario = Inventario.objects.select_related('producto').all().order_by('-actualizado')
    data = [serialize_inventario(i) for i in inventario]
    return JsonResponse(data, safe=False)
