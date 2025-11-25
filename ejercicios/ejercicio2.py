#EJERCICIO 2: Aplicando filtros en recuperación de registros
#Objetivo: Utilizar filtros en Django ORM para obtener registros específicos

import os
import sys
import django

# Agregar el directorio raíz al path de Python
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'proyecto_orm.settings')
django.setup()

from productos.models import Producto

print("=" * 60)
print("EJERCICIO 2: Aplicando Filtros")
print("=" * 60)

# 1. Productos con precio mayor a 50
print("\n1. Productos con precio mayor a 50:")
print("-" * 60)
productos_caros = Producto.objects.filter(precio__gt=50)
for p in productos_caros:
    print(f"   {p.nombre} - ${p.precio}")
print(f"\n   Total: {productos_caros.count()} productos")

# 2. Productos cuyo nombre empiece con "A"
print("\n2. Productos que empiezan con 'A':")
print("-" * 60)
productos_a = Producto.objects.filter(nombre__startswith='A')
for p in productos_a:
    print(f"   {p.nombre}")
print(f"\n   Total: {productos_a.count()} productos")

# 3. Productos disponibles
print("\n3. Productos disponibles:")
print("-" * 60)
productos_disponibles = Producto.objects.filter(disponible=True)
for p in productos_disponibles:
    print(f"   {p.nombre} - ${p.precio} - Stock disponible")
print(f"\n   Total: {productos_disponibles.count()} productos")

print("\n" + "=" * 60)
print("EXPLICACIÓN:")
print("=" * 60)
print("""
- filter(precio__gt=50): Filtra productos con precio MAYOR que 50
  '__gt' significa 'greater than' (mayor que)
  
- filter(nombre__startswith='A'): Filtra productos cuyo nombre EMPIECE con 'A'
  '__startswith' es case-sensitive (distingue mayúsculas)
  
- filter(disponible=True): Filtra productos que estén disponibles
  Coincidencia exacta con el valor booleano
""")
print("=" * 60)