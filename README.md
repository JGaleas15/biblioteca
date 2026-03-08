Sistema de Gestión de Biblioteca Digital

Descripción
Este proyecto implementa un sistema de gestión de biblioteca digital en Python utilizando Programación Orientada a Objetos (POO).

El sistema permite administrar:
- libros disponibles
- usuarios registrados
- préstamos y devoluciones
- búsquedas por título, autor o categoría

Clases implementadas

Libro
Representa un libro de la biblioteca con:
- título
- autor
- categoría
- ISBN
- estado de préstamo

Se utiliza una **tupla** para almacenar el título y el autor, ya que son datos inmutables.

Usuario
Representa a un usuario registrado con:
nombre
ID único 
lista de libros prestados

Se utiliza una lista para gestionar los libros prestados.

Biblioteca
Gestiona:
libros
usuarios
préstamos

Se utiliza:
diccionario para almacenar libros por ISBN
diccionario para almacenar usuarios por ID 
conjunto** para asegurar IDs únicos

Funcionalidades
Añadir libros
Quitar libros
Registrar usuarios
Dar de baja usuarios
Prestar libros
Devolver libros
Buscar libros por título
Buscar libros por autor
Buscar libros por categoría
Listar libros prestados por usuario

Estructuras de datos utilizadas
Tuplas:título y autor del libro
Listas:libros prestados por usuario
Diccionarios:almacenamiento de libros y usuarios
Conjuntos:control de IDs únicos

Ejecución
Ejecutar el programa con:

bash
python biblioteca.py