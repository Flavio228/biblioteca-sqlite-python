import sqlite3

conexion = sqlite3.connect("biblioteca.db")
cursor = conexion.cursor()

# CREAR TABLA
def crear_tabla(cursor):
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS libros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                autor TEXT NOT NULL,
                anio INTEGER,
                leido INTEGER DEFAULT 0 )
    """)

# INSERTAR LIBRO
def insertar_libro(cursor):
    titulo = input("Introduce el título del libro: ")
    titulo = titulo.strip()
    if titulo == "":
        print("El título no puede estar vacío.")
        return

    autor = input("Introduce el nombre del autor: ")
    autor = autor.strip()
    if autor == "":
        print("El autor no puede estar vacío.")
        return
    try:
        anio = int(input("Introduce el año de publicación: "))
    except ValueError:
        print("Debes introducir un número.")
        return

    cursor.execute(
        """
        INSERT INTO libros (titulo, autor, anio)
        VALUES(?, ?, ?)
        """,
        (titulo,autor,anio)
        )
    print("Libro añadido correctamente")

# MOSTRAR LIBRO
def mostrar_libro(libro):
    if libro[4] == 1:
        estado = "Leído"
    else:
        estado = "Pendiente"     

    print(f"ID: {libro[0]}")
    print(f"Título: {libro[1]}")
    print(f"Autor: {libro[2]}")
    print(f"Año: {libro[3]}")
    print(f"Estado: {estado}")
    print("---------------------")
    
        
# MOSTRAR LIBROS
def mostrar_libros(cursor):
    cursor.execute("SELECT * FROM libros")
    libros = cursor.fetchall()
    if len(libros) == 0:
        print("No hay libros guardados.")
        return
    
    for libro in libros:
        mostrar_libro(libro)

# ACTUALIZAR LIBRO
def marcar_leido(cursor):
    cursor.execute("SELECT * FROM libros")
    libros = cursor.fetchall()

    if len(libros) == 0:
        print("No hay libros guardados.")
        return

    for libro in libros:
        mostrar_libro(libro)

    try:
        id_libro = int(input("Introduce el ID del libro que quieres marcar como leído: "))
    except ValueError:
        print("Debes introducir un número.")
        return

    cursor.execute("""
    UPDATE libros
    SET leido = 1
    WHERE id = ?
    """, (id_libro,))

    if cursor.rowcount == 0:
        print("No existe ningún libro con ese ID.")
    else:
        print("Libro marcado como leído.")

# BUSCAR LIBRO
def buscar_libro(cursor):
    busqueda = input("Introduce texto para buscar por título o autor: ")
    busqueda = busqueda.strip()

    if busqueda == "":
        print("La búsqueda no puede estar vacía.")
        return
    patron = f"%{busqueda}%"

    cursor.execute("""
    SELECT * FROM libros
    WHERE titulo LIKE ? OR autor LIKE ?
    """,(patron, patron))
    resultado = cursor.fetchall()
    if not resultado:
        print("No se han encontrado libros en la biblioteca.") 
    else:
        for libro in resultado:
            mostrar_libro(libro)


# ELIMINAR LIBRO
def eliminar_libro(cursor):
    cursor.execute("SELECT * FROM libros")
    libros = cursor.fetchall()

    if len(libros) == 0:
        print("No hay libros guardados.")
        return

    for libro in libros:
        mostrar_libro(libro)
    
    try:
        id_libro = int(input("Introduce ID del libro que quieres eliminar: "))
    except ValueError:
        print("Debes introducir un número.")
        return
        
    cursor.execute("""
    DELETE FROM libros
    WHERE id = ?
    """, (id_libro,))
    
    if cursor.rowcount == 0:
        print("No existe ningún libro con ese id.")
    else:
        print("Libro eliminado correctamente.")
        
crear_tabla(cursor)
conexion.commit()


while True:

    print("1. Añadir un Libro.")
    print("2. Mostrar Libros.")
    print("3. Marcar como leído.")
    print("4. Buscar libro.")
    print("5. Eliminar libro.")
    print("6. Salir.")

    try:
        opcion = int(input("Introduce la opción deseada: "))
    except ValueError:
        print("Debes introducir un número.")
        continue


    if opcion == 1:
        insertar_libro(cursor)
        conexion.commit()
    elif opcion == 2:
        mostrar_libros(cursor)
    elif opcion == 3:
        marcar_leido(cursor)
        conexion.commit()       
    elif opcion == 4:    
        buscar_libro(cursor)
    elif opcion == 5:
        eliminar_libro(cursor)
        conexion.commit()   
    elif opcion == 6:
        print("Cerramos la biblioteca. ¡Hasta pronto!")
        break
    else:
        print("Opción no válida")



conexion.close()