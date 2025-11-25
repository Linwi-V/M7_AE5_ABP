#EJERCICIO 3: Ejecutando Queries SQL desde Django
#Objetivo: Escribir y ejecutar consultas SQL directamente usando raw()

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
print("EJERCICIO 3: Ejecutando Queries SQL con raw()")
print("=" * 60)

# Consulta SQL para obtener productos con precio menor a 100
sql = "SELECT * FROM productos_producto WHERE precio < 100"

print("\nConsulta SQL ejecutada:")
print(f"  {sql}")
print("\nResultados:")
print("-" * 60)

productos = Producto.objects.raw(sql)

for p in productos:
    print(f"ID: {p.id} | {p.nombre} - ${p.precio} | Disponible: {p.disponible}")

print("\n" + "=" * 60)
print("EXPLICACIÓN:")
print("=" * 60)
print("""
El método raw() permite ejecutar SQL personalizado directamente:

1. Escribe la consulta SQL como string
2. Pasa la consulta a Modelo.objects.raw(sql)
3. Django mapea automáticamente las columnas a los campos del modelo
4. Devuelve objetos del modelo, no tuplas

VENTAJAS:
- Control total sobre la consulta SQL
- Útil para consultas complejas que el ORM no puede expresar fácilmente
- Los resultados siguen siendo objetos del modelo

DESVENTAJAS:
- Pierdes la portabilidad entre bases de datos
- Más propenso a errores de sintaxis SQL
- Riesgo de SQL injection si no se sanitizan los parámetros
""")
print("=" * 60)