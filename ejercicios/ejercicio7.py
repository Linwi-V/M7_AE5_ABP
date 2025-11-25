#EJERCICIO 7: Añadiendo Anotaciones en Consultas
#Objetivo: Usar annotate() para calcular campos adicionales en las consultas

import os
import sys
import django

# Agregar el directorio raíz al path de Python
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'proyecto_orm.settings')
django.setup()

from productos.models import Producto
from django.db.models import F, ExpressionWrapper, DecimalField

print("=" * 60)
print("EJERCICIO 7: Anotaciones en Consultas")
print("=" * 60)

print("\nCalculando precio con impuesto (16% IVA):")
print("-" * 60)

# annotate() agrega un campo calculado a cada objeto del queryset
productos = Producto.objects.annotate(
    precio_con_impuesto=ExpressionWrapper(
        F('precio') * 1.16,
        output_field=DecimalField(max_digits=10, decimal_places=2)
    )
)

print(f"\n{'Producto':<15} {'Precio Original':>15} {'Precio + IVA':>15}")
print("-" * 60)

for p in productos:
    print(f"{p.nombre:<15} ${p.precio:>14.2f} ${p.precio_con_impuesto:>14.2f}")

print("\n" + "=" * 60)
print("EXPLICACION DE ANNOTATE()")
print("=" * 60)
print("""
annotate() permite agregar campos calculados o agregados a cada 
objeto del queryset sin modificar el modelo en la base de datos.

COMPONENTES UTILIZADOS:
-----------------------

1. F('campo'):
   - Referencia al valor de un campo del modelo
   - Permite operaciones a nivel de base de datos
   - Mas eficiente que traer datos y calcular en Python

2. ExpressionWrapper:
   - Envuelve expresiones complejas
   - Define el tipo de dato del resultado (output_field)
   - Necesario para operaciones aritmeticas

3. output_field:
   - Define el tipo de campo del resultado
   - DecimalField para mantener precision en calculos monetarios

VENTAJAS:
---------
- Los calculos se realizan en la base de datos (mas rapido)
- No modifica el modelo original
- El campo calculado esta disponible como atributo del objeto
- Se puede usar en filtros, ordenamiento, etc.

OTROS USOS DE annotate():
-------------------------
- Contar relaciones: annotate(num_pedidos=Count('pedidos'))
- Sumar valores: annotate(total=Sum('precio'))
- Promedios: annotate(precio_promedio=Avg('precio'))
- Concatenar strings: annotate(nombre_completo=Concat('nombre', 'apellido'))

SQL GENERADO:
-------------
Django genera SQL similar a:
SELECT *, (precio * 1.16) AS precio_con_impuesto 
FROM productos_producto;
""")
print("=" * 60)