# Exportación para IA - Hidden Kitchen

## 1. Resumen general
Proyecto Django para gestionar pedidos de una cocina oculta. Permite:
- registrar clientes
- crear pedidos con menú, teléfono y observaciones
- ver historial de pedidos
- consultar productos e inventario
- enviar mensajes pre-cargados por WhatsApp
- exponer una API simple en JSON

## 2. Stack técnico
- Python
- Django 6.0.7
- SQLite
- Templates HTML simples con CSS inline
- API manual sin Django REST Framework

## 3. Estructura del proyecto
- hidden_kitchen/: configuración principal del proyecto Django
- pedidos/: aplicación principal con modelos, vistas, formularios, URLs y API
- templates/pedidos/: plantillas HTML para las páginas web
- static/: archivos estáticos, manifest y service worker
- db.sqlite3: base de datos local

## 4. Modelos principales
### Cliente
Campos:
- nombre
- email
- telefono
- direccion
- fecha_creacion

Reglas:
- nombre debe ser único sin importar mayúsculas/minúsculas

### Producto
Campos:
- nombre
- descripcion
- precio
- activo
- fecha_creacion

### Inventario
Campos:
- producto (FK)
- cantidad
- ubicacion
- actualizado

### Pedido
Campos:
- cliente
- telefono_cliente
- plato
- observaciones
- estado
- fecha_creacion

Estados posibles:
- pendiente
- en_preparacion
- listo

Menús disponibles:
- menu_1
- menu_2
- menu_3
- menu_4
- menu_5

## 5. Vistas principales
Archivos:
- pedidos/views.py

Vistas:
- home(): página principal para crear pedidos y ver los últimos pedidos
- clientes(): página para registrar clientes
- productos(): listado de productos
- inventario(): listado de inventario
- historial(): historial completo de pedidos

## 6. Formularios
Archivos:
- pedidos/forms.py

Formularios:
- PedidoForm: crea pedidos desde la web
- ClienteForm: crea clientes y valida duplicados por nombre

## 7. URLs
Archivos:
- pedidos/urls.py

Rutas principales:
- / -> home
- /clientes/ -> clientes
- /productos/ -> productos
- /inventario/ -> inventario
- /historial/ -> historial
- /api/pedidos/ -> API de pedidos
- /api/pedidos/<id>/ -> detalle de pedido
- /api/clientes/ -> API de clientes
- /api/productos/ -> API de productos
- /api/inventario/ -> API de inventario

## 8. API
Archivos:
- pedidos/api.py

Funcionalidades:
- Crear, listar y actualizar pedidos
- Crear y listar clientes
- Crear y listar productos
- Crear y listar inventario
- Soporte para búsqueda de clientes con query param q

## 9. Funcionalidades de la interfaz
- Autocompletado de clientes al escribir el nombre
- Carga del teléfono del cliente si existe en la base de datos
- Botón para abrir WhatsApp con un mensaje pre-cargado
- Precio fijo mostrado en el mensaje de WhatsApp: 20.000 COP
- Mensaje con pregunta de confirmación: “Responde SÍ si confirmas o NO si no deseas este pedido.”

## 10. Reglas de negocio destacadas
- No se permiten clientes duplicados por nombre (case-insensitive)
- El pedido puede incluir teléfono del cliente para WhatsApp
- El sistema está pensado como una demo o MVP simple, no como una plataforma empresarial completa

## 11. Configuración de despliegue
Archivos relacionados:
- requirements.txt
- runtime.txt
- README_DEPLOY_PYTHONANYWHERE.md
- hidden_kitchen/settings.py

Notas de despliegue:
- preparado para PythonAnywhere
- usa variables de entorno para secret key, debug y allowed hosts
- staticfiles apuntan a staticfiles/

## 12. Comandos útiles
Iniciar servidor local:
- python manage.py migrate
- python manage.py runserver

Verificar proyecto:
- python manage.py check

## 13. Resumen ejecutivo para una IA
Este repositorio es una aplicación Django sencilla para administrar pedidos de una cocina. El usuario puede registrar clientes, crear pedidos, revisar el historial, y enviar mensajes de confirmación por WhatsApp. La arquitectura es simple, con modelos, formularios, vistas renderizadas en templates y una API JSON básica. La lógica principal está en pedidos/models.py, pedidos/views.py, pedidos/forms.py y pedidos/api.py.
