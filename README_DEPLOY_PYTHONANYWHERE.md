# Despliegue en PythonAnywhere

## Pasos rápidos

1. Crear una cuenta gratuita en PythonAnywhere.
2. Subir el repositorio al GitHub o usar `git clone` en PythonAnywhere.
3. Crear un nuevo "Web app" en PythonAnywhere.
   - Seleccionar `Manual configuration`
   - Elegir Python 3.14 o compatible.
4. En `Source code`, colocar el path a tu proyecto.
   - Ejemplo: `/home/<usuario>/hidden_kitchen`
5. En `Virtualenv`, crear o usar uno con las dependencias.
   - Ejemplo: `/home/<usuario>/.virtualenvs/hidden_kitchen`
6. Subir `requirements.txt` y ejecutar:
   - `pip install -r requirements.txt`
7. Configurar el `WSGI file`:
   - En el archivo WSGI, agregar:
     ```python
     import os
     import sys

     path = '/home/<usuario>/hidden_kitchen'
     if path not in sys.path:
         sys.path.insert(0, path)

     os.environ['DJANGO_SETTINGS_MODULE'] = 'hidden_kitchen.settings'
     os.environ['DJANGO_DEBUG'] = 'False'
     os.environ['DJANGO_ALLOWED_HOSTS'] = '<usuario>.pythonanywhere.com'
     os.environ['DJANGO_SECRET_KEY'] = '<clave-segura>'

     from django.core.wsgi import get_wsgi_application
     application = get_wsgi_application()
     ```
8. En `Static files`, mapear:
   - `/static/` -> `/home/<usuario>/hidden_kitchen/static`
9. Ejecutar migraciones:
   - `python manage.py migrate`
10. Reiniciar la app web en PythonAnywhere.

## Nota
- PythonAnywhere usa SQLite bien en plan gratuito, pero la base de datos no está pensada para producción intensa.
- Mantén `DEBUG = False` en producción.
