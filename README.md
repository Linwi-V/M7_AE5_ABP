# **Módulo 7 Actividad AE5 Individual – Django ORM y SQL Avanzado**

Proyecto desarrollado como parte del Módulo 7 del Bootcamp de Desarrollo Full Stack Python.

Este trabajo consiste en la implementación de ejercicios prácticos utilizando el ORM de Django, consultas SQL personalizadas, cursores, procedimientos almacenados e índices, aplicados sobre un modelo `Producto`.

## **Descripción del Proyecto**

El proyecto explora diferentes formas de interactuar con una base de datos MySQL empleando Django, desde consultas básicas con ORM hasta ejecución manual de SQL.

Los ejercicios incluyen temas como:

* Recuperación y filtrado de datos.
* Uso de `raw()` para ejecutar SQL personalizado.
* Uso de cursores con `connection.cursor()`.
* Creación y uso de índices.
* Exclusión de campos.
* Anotaciones con cálculos.
* Parámetros en consultas SQL.
* Llamado de procedimientos almacenados desde Django.

Los once ejercicios están organizados en archivos independientes dentro del proyecto.

## **Modelo Utilizado**

El modelo base para los ejercicios es:

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=5, decimal_places=2)
    disponible = models.BooleanField()

    def__str__(self):
        return self.nombre

## **Tecnologías Utilizadas**

* Python 3.12
* Django
* MySQL
* mysqlclient
* Git / GitHub

## **Estructura del Proyecto**

M7_AE5_ABP/
├── manage.py
├── README.md
├── proyecto_orm/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── productos/
    ├── migrations/
    ├── models.py
    ├── scripts/
    │   ├── ejercicio1.py
    │   ├── ejercicio2.py
    │   ├── ...
    │   └── ejercicio11.md
    └── apps.py

## **Contenido de los Ejercicios**

Los archivos en /proyectos_orm/ejercicios contienen:

* Ejercicio 1: Recuperación de registros con ORM
* Ejercicio 2: Filtros por precio, prefijo y disponibilidad
* Ejercicio 3: Consultas SQL con `raw()`
* Ejercicio 4: Mapeo de resultados SQL al modelo
* Ejercicio 5: Creación y uso de índices
* Ejercicio 6: Exclusión de campos
* Ejercicio 7: Anotaciones con `annotate()`
* Ejercicio 8: Parámetros en `raw()`
* Ejercicio 9: SQL directo con cursores
* Ejercicio 10: Conexiones manuales y cursores
* Ejercicio 11: Procedimientos almacenados y `callproc()`

Cada script incluye su explicación correspondiente dentro del código.

## **Autor**

Linwi Vargas – Productor de Videojuegos en formación

* GitHub: @Linwi-V
* LinkedIn: Linwi Vargas Campos
* Itch.io: linwi.itch.io

Proyecto desarrollado como parte del Bootcamp de Desarrollo Full Stack Python – Actividad AE5 del Módulo 7.
