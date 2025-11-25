#EJERCICIO 1: Recuperando registros con Django ORM
#Objetivo: Recuperar todos los registros de la tabla Producto

import os
import sys
import django

# Agregar el directorio raíz al path de Python
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'proyecto_orm.settings')
django.setup()

from productos.models import Producto

print("=" * 50)
print("EJERCICIO 1: Recuperando todos los productos")
print("=" * 50)

# Recuperar todos los productos
todos_productos = Producto.objects.all()

print(f"\nTotal de productos: {todos_productos.count()}\n")

# Mostrar los resultados
for producto in todos_productos:
    print(f"ID: {producto.id} | Nombre: {producto.nombre} | Precio: ${producto.precio} | Disponible: {producto.disponible}")

print("\n" + "=" * 50)
print("SQL generado:")
print(todos_productos.query)
print("=" * 50)