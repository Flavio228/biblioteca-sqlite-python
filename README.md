# Biblioteca con SQLite en Python

Proyecto de consola desarrollado en Python para gestionar una biblioteca de libros utilizando una base de datos SQLite.

Este proyecto es una evolución de una versión anterior realizada con JSON. El objetivo principal ha sido aprender a trabajar con una base de datos relacional sencilla, aplicar operaciones CRUD y organizar el código en funciones.

## Funcionalidades

El programa permite:

- Añadir libros a la biblioteca.
- Mostrar todos los libros guardados.
- Marcar un libro como leído.
- Buscar libros por título o autor.
- Eliminar libros por ID.
- Guardar los datos de forma persistente en una base de datos SQLite.

## Tecnologías utilizadas

- Python
- SQLite
- Módulo `sqlite3`
- Git y GitHub

## Base de datos

El proyecto utiliza una base de datos local llamada `biblioteca.db`.

La tabla principal se llama `libros` y guarda la información básica de cada libro:

| Campo | Tipo | Descripción |
|---|---|---|
| id | INTEGER | Identificador único del libro |
| titulo | TEXT | Título del libro |
| autor | TEXT | Autor del libro |
| anio | INTEGER | Año de publicación |
| leido | INTEGER | Estado del libro: 0 pendiente, 1 leído |

La base de datos y la tabla se crean automáticamente al ejecutar el programa si todavía no existen.

## Operaciones CRUD

En este proyecto he trabajado las operaciones básicas de un CRUD usando SQL desde Python:

| Operación | SQL utilizado | Función |
|---|---|---|
| Crear | INSERT INTO | `insertar_libro()` |
| Leer | SELECT | `mostrar_libros()` / `buscar_libro()` |
| Actualizar | UPDATE | `marcar_leido()` |
| Eliminar | DELETE | `eliminar_libro()` |

## Organización del código

El programa está dividido en funciones para separar responsabilidades y hacer el código más claro.

Una de las mejoras aplicadas ha sido crear la función `mostrar_libro()`, encargada de mostrar por pantalla los datos de un único libro. De esta forma, otras funciones como `mostrar_libros()` y `buscar_libro()` pueden reutilizarla sin repetir el mismo bloque de código.

Esto me ha ayudado a entender mejor cómo organizar un programa en partes más pequeñas, reutilizables y fáciles de mantener.

## Qué he aprendido

Con este proyecto he practicado:

- Crear y conectar una base de datos SQLite desde Python.
- Crear tablas con `CREATE TABLE IF NOT EXISTS`.
- Insertar registros con `INSERT INTO`.
- Consultar datos con `SELECT`.
- Filtrar resultados con `WHERE` y `LIKE`.
- Actualizar registros con `UPDATE`.
- Eliminar registros con `DELETE`.
- Usar parámetros seguros en SQL con `?`.
- Trabajar con `cursor.execute()` y `fetchall()`.
- Usar `commit()` para guardar cambios en la base de datos.
- Organizar el programa en funciones.
- Reutilizar código mediante funciones auxiliares.
- Validar entradas del usuario.
- Controlar errores con `try/except`.
- Crear un menú interactivo en consola.

## Cómo ejecutar el proyecto

1. Clonar el repositorio:

```bash
git clone URL_DEL_REPOSITORIO
```

2. Entrar en la carpeta del proyecto:

```bash
cd biblioteca-sqlite-python
```

3. Ejecutar el programa:

```bash
python main.py
```

## Estructura del proyecto

```text
biblioteca-sqlite-python/
│
├── main.py
├── README.md
└── .gitignore
```

## Nota sobre la base de datos

El archivo `biblioteca.db` no se sube al repositorio porque es una base de datos local generada automáticamente.

Al ejecutar el programa, SQLite crea la base de datos y la tabla necesarias si no existen.

## Próximos pasos

Este proyecto queda como práctica de Python y SQLite. Más adelante podría evolucionar hacia una versión con FastAPI para convertirlo en una API conectada a base de datos.