# EJERCICIO 9: Ejecutando SQL Personalizado Directamente
# Objetivo: Usar connection.cursor() para ejecutar INSERT, UPDATE o DELETE directamente en la base de datos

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
print("EJERCICIO 9: Ejecutando SQL Personalizado Directamente con cursor()")
print("=" * 60)

# ---------------------------------------------------------
# 1. INSERT
# ---------------------------------------------------------
sql_insert = """
    INSERT INTO productos_producto (nombre, precio, disponible)
    VALUES (%s, %s, %s)
"""

print("\nConsulta SQL INSERT ejecutada:")
print(sql_insert)

with connection.cursor() as cursor:
    cursor.execute(sql_insert, ["Mouse Gamer", 299.99, True])

print("✔ Producto insertado correctamente.")


# ---------------------------------------------------------
# 2. UPDATE
# ---------------------------------------------------------
sql_update = """
    UPDATE productos_producto
    SET precio = %s
    WHERE nombre = %s
"""

print("\nConsulta SQL UPDATE ejecutada:")
print(sql_update)

with connection.cursor() as cursor:
    cursor.execute(sql_update, [349.99, "Mouse Gamer"])

print("✔ Precio actualizado correctamente.")


# ---------------------------------------------------------
# 3. DELETE
# ---------------------------------------------------------
sql_delete = """
    DELETE FROM productos_producto
    WHERE nombre = %s
"""

print("\nConsulta SQL DELETE ejecutada:")
print(sql_delete)

with connection.cursor() as cursor:
    cursor.execute(sql_delete, ["Mouse Gamer"])

print("✔ Producto eliminado correctamente.")


print("\n" + "=" * 60)
print("EXPLICACIÓN DEL USO DE connection.cursor()")
print("=" * 60)
print("""
Django permite ejecutar SQL completamente personalizado mediante connection.cursor().
Esto es útil cuando se requiere ejecutar operaciones que:

1. NO son fácilmente realizables con el ORM.
2. Necesitan alto rendimiento (operaciones masivas).
3. Requieren SQL complejo como:
   - Funciones avanzadas de la base de datos
   - Triggers
   - Querys muy optimizadas
   - Manipulación directa de datos

VENTAJAS:
- Máximo control sobre la base de datos.
- Permite ejecutar comandos SQL nativos.
- Adecuado para mantenimiento y tareas de bajo nivel.

DESVENTAJAS:
- Se pierde seguridad y abstracción del ORM.
- No se generan objetos Django (son cambios directos).
- Requiere conocer SQL del motor de base de datos.
- Puede ser riesgoso si no se usan parámetros (evita inyección SQL).

RECOMENDACIÓN:
Usa cursor() solo cuando:
- Realmente necesitas una operación SQL avanzada,
- Requieres máximo rendimiento,
- O el ORM no soporta la operación.

Para operaciones comunes, es mejor usar el ORM de Django.
""")
print("=" * 60)
