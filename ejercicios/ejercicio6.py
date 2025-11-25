#EJERCICIO 6: Exclusión de Campos del Modelo
#Objetivo: Recuperar productos excluyendo ciertos campos y entender cómo Django maneja la omisión de campos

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
print("EJERCICIO 6: Exclusión de Campos")
print("=" * 60)

print("\nMETODO 1: Usando defer() para excluir campos")
print("-" * 60)

# defer() excluye el campo 'disponible' de la consulta inicial
productos_defer = Producto.objects.defer('disponible')

print("\nProductos (sin cargar el campo 'disponible'):")
for p in productos_defer:
    print(f"ID: {p.id} | {p.nombre} - ${p.precio}")
    # Si intentamos acceder a 'disponible', Django hará una nueva consulta
    # print(p.disponible)  # Esto haría una consulta adicional

print("\n\nMETODO 2: Usando only() para incluir solo campos específicos")
print("-" * 60)

# only() carga SOLO los campos especificados (más el id)
productos_only = Producto.objects.only('nombre', 'precio')

print("\nProductos (solo nombre y precio cargados):")
for p in productos_only:
    print(f"{p.nombre} - ${p.precio}")
    # 'disponible' NO está cargado, accederlo requeriría otra consulta

print("\n\nMETODO 3: Usando values() para obtener diccionarios")
print("-" * 60)

# values() devuelve diccionarios en lugar de objetos del modelo
productos_values = Producto.objects.values('id', 'nombre', 'precio')

print("\nProductos como diccionarios (sin 'disponible'):")
for p in productos_values:
    print(f"ID: {p['id']} | {p['nombre']} - ${p['precio']}")

print("\n" + "=" * 60)
print("EXPLICACION: Como Django Maneja la Omision de Campos")
print("=" * 60)
print("""
1. defer(*campos):
   - Excluye los campos especificados de la consulta inicial
   - Los campos excluidos se cargan solo si los accedes
   - Util para evitar cargar campos grandes (ej: texto largo, imagenes)
   - Devuelve instancias del modelo

2. only(*campos):
   - Carga unicamente los campos especificados (mas el id)
   - Todos los demas campos se cargan bajo demanda
   - Util cuando solo necesitas pocos campos de un modelo grande
   - Devuelve instancias del modelo

3. values(*campos):
   - Devuelve diccionarios en lugar de objetos del modelo
   - Solo incluye los campos especificados
   - Mas eficiente en memoria
   - No devuelve instancias del modelo

4. values_list(*campos):
   - Similar a values() pero devuelve tuplas en lugar de diccionarios
   - Aun mas eficiente que values()

CUANDO USAR CADA UNO:
---------------------
- defer/only: Cuando necesitas objetos del modelo pero quieres optimizar
- values: Cuando solo necesitas los datos como diccionarios
- values_list: Cuando solo necesitas los datos como tuplas simples

IMPORTANTE:
-----------
Si accedes a un campo excluido con defer() u only(), Django hara 
una consulta adicional a la base de datos para obtener ese campo.
Esto puede causar problemas de rendimiento si se hace en un loop.
""")
print("=" * 60)