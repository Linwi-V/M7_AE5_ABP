#EJERCICIO 4: Mapeando campos de consultas al modelo
#Objetivo: Ejecutar consultas SQL personalizadas y mapear correctamente los resultados a instancias del modelo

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
print("EJERCICIO 4: Mapeando Campos al Modelo")
print("=" * 60)

# Consulta SQL personalizada que selecciona campos específicos
sql = """
    SELECT id, nombre, precio, disponible 
    FROM productos_producto 
    WHERE disponible = 1 
    ORDER BY precio DESC
"""

print("\nConsulta SQL ejecutada:")
print(sql)
print("\nResultados (ordenados por precio descendente):")
print("-" * 60)

productos = Producto.objects.raw(sql)

for p in productos:
    estado = "Disponible" if p.disponible else "No disponible"
    print(f"ID: {p.id:2} | {p.nombre:15} | ${p.precio:8.2f} | {estado}")

print("\n" + "=" * 60)
print("EXPLICACIÓN DEL MAPEO:")
print("=" * 60)
print("""
Django mapea automáticamente las columnas SQL a los campos del modelo:

1. REQUISITOS para el mapeo:
   - La consulta DEBE incluir la columna 'id' (primary key)
   - Los nombres de columnas deben coincidir con los campos del modelo
   
2. MAPEO AUTOMÁTICO:
   - id        → producto.id
   - nombre    → producto.nombre
   - precio    → producto.precio
   - disponible → producto.disponible

3. ACCESO A LOS DATOS:
   - Una vez mapeados, accedes a los campos como atributos normales
   - producto.nombre, producto.precio, etc.

4. CAMPOS NO INCLUIDOS:
   - Si la consulta no incluye un campo (ej: fecha_creacion)
   - Ese campo NO estará disponible en el objeto
   - Intentar accederlo causará un error

VENTAJA: Puedes seleccionar solo los campos que necesitas, 
         optimizando el rendimiento de la consulta.
""")
print("=" * 60)