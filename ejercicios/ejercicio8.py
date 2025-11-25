#EJERCICIO 8: Pasando Parámetros a raw()
#Objetivo: Ejecutar consultas con raw() utilizando parámetros seguros en lugar de valores fijos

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
print("EJERCICIO 8: Parametros en raw()")
print("=" * 60)

print("\nMETODO INCORRECTO: Valores fijos en el SQL")
print("-" * 60)
print("""
SQL mal hecho (vulnerable a SQL injection):
sql = "SELECT * FROM productos_producto WHERE precio > 100"
productos = Producto.objects.raw(sql)

PROBLEMA: Si el valor viene del usuario, puede inyectar codigo SQL malicioso.
""")

print("\nMETODO CORRECTO: Usando parametros")
print("-" * 60)

# Parametros que vendrian del usuario
precio_minimo = 100
nombre_inicial = 'M'

# SQL con placeholders (%s)
sql = """
    SELECT * FROM productos_producto 
    WHERE precio > %s AND nombre LIKE %s
"""

# Pasar parametros como tupla
productos = Producto.objects.raw(sql, [precio_minimo, f'{nombre_inicial}%'])

print(f"\nProductos con precio > ${precio_minimo} y nombre que empieza con '{nombre_inicial}':")
print("-" * 60)

for p in productos:
    print(f"{p.nombre} - ${p.precio} - Disponible: {p.disponible}")

print("\n" + "=" * 60)
print("OTRO EJEMPLO: Parametros con diccionario")
print("=" * 60)

# Tambien se pueden usar parametros nombrados con diccionario
sql_nombrado = """
    SELECT * FROM productos_producto 
    WHERE precio BETWEEN %(min_precio)s AND %(max_precio)s
"""

parametros = {
    'min_precio': 50,
    'max_precio': 200
}

productos_rango = Producto.objects.raw(sql_nombrado, parametros)

print(f"\nProductos entre ${parametros['min_precio']} y ${parametros['max_precio']}:")
print("-" * 60)

for p in productos_rango:
    print(f"{p.nombre} - ${p.precio}")

print("\n" + "=" * 60)
print("DIFERENCIAS Y BENEFICIOS")
print("=" * 60)
print("""
METODO 1: Valores fijos (INSEGURO)
-----------------------------------
sql = "SELECT * FROM productos WHERE precio > 100"
productos = Producto.objects.raw(sql)

PROBLEMAS:
- Vulnerable a SQL injection si el valor viene del usuario
- No reutilizable con diferentes valores
- Dificil de mantener

METODO 2: Parametros posicionales (SEGURO)
-------------------------------------------
sql = "SELECT * FROM productos WHERE precio > %s"
productos = Producto.objects.raw(sql, [100])

VENTAJAS:
- Django sanitiza automaticamente los parametros
- Protege contra SQL injection
- Reutilizable con diferentes valores

METODO 3: Parametros nombrados (MAS LEGIBLE)
---------------------------------------------
sql = "SELECT * FROM productos WHERE precio > %(precio)s"
productos = Producto.objects.raw(sql, {'precio': 100})

VENTAJAS ADICIONALES:
- Mas legible cuando hay muchos parametros
- No importa el orden de los parametros
- Auto-documenta el proposito de cada valor

PREVENCION DE SQL INJECTION:
-----------------------------
Parametros CORRECTOS:
  raw("SELECT * FROM tabla WHERE id = %s", [user_input])
  Django escapa automaticamente user_input

Concatenacion INCORRECTA:
  raw(f"SELECT * FROM tabla WHERE id = {user_input}")
  PELIGRO: Si user_input = "1 OR 1=1", retorna TODA la tabla

REGLA DE ORO:
-------------
NUNCA uses f-strings o concatenacion para valores de usuario.
SIEMPRE usa parametros con %s o %(nombre)s.
""")
print("=" * 60)