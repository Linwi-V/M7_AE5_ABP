#EJERCICIO 5: Realizando búsquedas de índice
#Objetivo: Investigar qué son los índices en bases de datos, crear uno y verificar su impacto

import os
import sys
import django

# Agregar el directorio raíz al path de Python
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'proyecto_orm.settings')
django.setup()

from productos.models import Producto
from django.db import connection

print("=" * 60)
print("EJERCICIO 5: Índices en Bases de Datos")
print("=" * 60)

print("\n¿QUÉ SON LOS ÍNDICES?")
print("-" * 60)
print("""
Los índices son estructuras de datos que mejoran la velocidad 
de las operaciones de búsqueda en una tabla de base de datos.

Funcionan como el índice de un libro:
- En lugar de leer todo el libro (tabla completa)
- Vas directamente a la página (registro) que necesitas
""")

print("\nVENTAJAS:")
print("-" * 60)
print("""
1. Búsquedas MÁS RÁPIDAS (especialmente en tablas grandes)
2. Mejora el rendimiento de consultas con WHERE, ORDER BY, JOIN
3. Acelera la recuperación de datos
""")

print("\nDESVENTAJAS:")
print("-" * 60)
print("""
1. Ocupan espacio adicional en disco
2. Las operaciones INSERT/UPDATE/DELETE son más lentas
   (porque también se debe actualizar el índice)
3. Demasiados índices pueden reducir el rendimiento general
""")

print("\n" + "=" * 60)
print("ÍNDICE CREADO EN EL MODELO")
print("=" * 60)
print("""
En models.py se definió:

class Meta:
    indexes = [
        models.Index(fields=['nombre'], name='idx_nombre'),
    ]

Esto crea un índice en el campo 'nombre' automáticamente.
""")

print("\n" + "=" * 60)
print("VERIFICANDO ÍNDICES EN LA TABLA")
print("=" * 60)

with connection.cursor() as cursor:
    cursor.execute("SHOW INDEX FROM productos_producto;")
    indices = cursor.fetchall()
    
    print("\nÍndices existentes:")
    print("-" * 60)
    for idx in indices:
        print(f"Tabla: {idx[0]}")
        print(f"  Nombre del índice: {idx[2]}")
        print(f"  Columna: {idx[4]}")
        print(f"  Único: {'Sí' if idx[1] == 0 else 'No'}")
        print()

print("=" * 60)
print("PRUEBA DE BÚSQUEDA CON ÍNDICE")
print("=" * 60)

# Búsqueda que usa el índice
productos = Producto.objects.filter(nombre__startswith='M')

print(f"\nProductos que empiezan con 'M': {productos.count()}")
for p in productos:
    print(f"  - {p.nombre} (${p.precio})")

print("\nIMPACTO DEL ÍNDICE:")
print("-" * 60)
print("""
Con el índice en 'nombre':
- La búsqueda es más rápida (especialmente con miles de registros)
- MySQL puede localizar los registros directamente
- Sin índice, MySQL tendría que escanear toda la tabla

En tablas pequeñas (como esta de 8 productos) la diferencia 
es imperceptible, pero en tablas con miles o millones de 
registros, el índice puede reducir el tiempo de búsqueda 
de segundos a milisegundos.
""")
print("=" * 60)