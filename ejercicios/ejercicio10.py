# EJERCICIO 10: Conexiones y Cursores
# Objetivo: Crear una conexión manual a la base de datos, recuperar datos con cursor y explicar ventajas y desventajas frente al ORM.

import os
import sys
import django

# Agregar el directorio raíz al path de Python
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'proyecto_orm.settings')
django.setup()

from django.db import connection

print("=" * 60)
print("EJERCICIO 10: Conexiones y Cursores en Django")
print("=" * 60)

# ---------------------------------------------------------
# Consulta SQL
# ---------------------------------------------------------
sql = """
    SELECT id, nombre, precio, disponible
    FROM productos_producto
    ORDER BY id ASC
"""

print("\nConsulta SQL ejecutada:")
print(sql)
print("\nResultados obtenidos con cursor():")
print("-" * 60)

# ---------------------------------------------------------
# Uso manual del cursor
# ---------------------------------------------------------
with connection.cursor() as cursor:
    cursor.execute(sql)
    filas = cursor.fetchall()   # Recupera todas las filas (tuplas)

# Imprimir los resultados
for fila in filas:
    id_prod, nombre, precio, disponible = fila
    estado = "Disponible" if disponible else "No disponible"
    print(f"ID: {id_prod:2} | {nombre:15} | ${precio:8.2f} | {estado}")

print("\n" + "=" * 60)
print("EXPLICACIÓN DEL USO DE CONEXIONES Y CURSORES")
print("=" * 60)
print("""
Cuando usas 'connection.cursor()', estás interactuando directamente con la base de datos
sin pasar por el ORM de Django.

¿QUÉ SIGNIFICA ESTO?

1. ACCESO DIRECTO:
   - Envías SQL puro al motor de base de datos.
   - Obtienes datos como tuplas (no como objetos del modelo).

2. NO HAY MAPEO A MODELOS:
   - Django NO convierte resultados en instancias de Producto.
   - Solo devuelve una lista de tuplas con los valores.

3. FLEXIBILIDAD TOTAL:
   - Puedes ejecutar cualquier SQL que el motor soporte.
   - Ideal para consultas complejas, optimizadas o procedimientos almacenados.

VENTAJAS DE USAR CURSOR():
--------------------------------
Mayor velocidad para operaciones masivas  
Control total del SQL  
Útil para tareas especiales (reportes, optimizaciones, migraciones)  
Permite llamar funciones SQL avanzadas  

DESVENTAJAS:
--------------------------------
No hay protección automática contra errores  
No hay validaciones del ORM  
Resultados menos amigables (tuplas)  
Menos portable entre distintas bases de datos  

Cuando usar connection.cursor():
--------------------------------
- Cuando el ORM no puede formar la consulta.
- Cuando necesitas rendimiento extremo.
- Cuando trabajas con funciones/procedimientos SQL.
- Cuando requieres SQL altamente optimizado.

Para la mayoría de operaciones comunes, se recomienda seguir usando el ORM.
""")
print("=" * 60)
