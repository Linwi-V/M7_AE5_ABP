# Ejercicio 11: Invocación a Procedimientos Almacenados en Django

## Objetivo

* Investigar qué son los procedimientos almacenados.
* Explicar cómo se utilizan en Django.
* Invocar un procedimiento almacenado con `cursor.callproc()`

## ¿Qué es un procedimiento almacenado?

Un procedimiento almacenado es un conjunto de instrucciones SQL que se guardan directamente en el motor de base de datos y pueden ejecutarse posteriormente mediante una llamada por su nombre.

Su propósito es centralizar lógica en la base de datos, mejorar el rendimiento y facilitar la reutilización de procesos complejos. Se utilizan ampliamente en sistemas donde la lógica de datos es crítica o donde se manejan grandes volúmenes de información.

Principales beneficios:

* Reducción del tráfico entre la aplicación y la base de datos, ya que el procesamiento ocurre en el servidor.
* Reutilización de lógica SQL repetitiva.
* Seguridad adicional mediante encapsulación de operaciones.
* Mejor rendimiento en operaciones complejas.

## Creación de un procedimiento almacenado (Ejemplo en MySQL)

El siguiente procedimiento almacenado recibe un valor mínimo de precio y devuelve los productos cuyo precio es mayor.

DELIMITER $$

CREATE PROCEDURE obtener_productos_caros (IN precio_min DECIMAL(10,2))
BEGIN
    SELECT id, nombre, precio, disponible
    FROM productos_producto
    WHERE precio > precio_min;
END$$

DELIMITER ;

## Ejecución del procedimiento almacenado desde Django

Django permite invocar procedimientos almacenados mediante `connection.cursor()` y el método `callproc()`.

### Ejemplo en Python

import os
import sys
import django

#Configurar entorno en Django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'proyecto_orm.settings')
django.setup()

from django.db import connection

print("=" * 60)
print("EJERCICIO 11: Llamando a un Procedimiento Almacenado")
print("=" * 60)

with connection.cursor() as cursor:
    # Llamar al procedimiento con un parámetro
    cursor.callproc("obtener_productos_caros", [100])

    # Obtener los resultados retornados por el procedimiento
    resultados = cursor.fetchall()

print("\nResultados obtenidos:")
print("-" * 60)

for fila in resultados:
    id_prod, nombre, precio, disponible = fila
    estado = "Disponible" if disponible else "No disponible"
    print(f"ID: {id_prod:3} | {nombre:15} | ${precio:8.2f} | {estado}")

print("\n" + "=" * 60)
print("EXPLICACIÓN")
print("=" * 60)

El método cursor.callproc() permite ejecutar procedimientos almacenados directamente
desde Django. A diferencia de una consulta raw, el procedimiento encapsula la lógica
dentro de la base de datos.

Ventajas:

- Mayor rendimiento en operaciones complejas.
- Centralización de la lógica SQL.
- Reutilización estándar dentro de la base de datos.
- Reducción de la carga lógica en el servidor de aplicación.

Desventajas:

- Dependencia del motor de base de datos (menos portable).
- Mayor complejidad al depurar.
- Los resultados se devuelven como tuplas, no como objetos del modelo.

El uso de procedimientos almacenados es recomendable cuando existe lógica compleja
que debe ejecutarse en la base de datos o cuando se busca mejorar el rendimiento
en operaciones pesadas.


<pre class="overflow-visible!" data-start="1744" data-end="3469"><div class="contain-inline-size rounded-2xl relative bg-token-sidebar-surface-primary"></div></pre>
