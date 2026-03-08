# =========================================
# SISTEMA DE GESTIÓN DE BIBLIOTECA DIGITAL
# =========================================

class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        self.datos_fijos = (titulo, autor)   # (titulo, autor)
        self.categoria = categoria
        self.isbn = isbn
        self.prestado = False
    def obtener_titulo(self):
        return self.datos_fijos[0]
    def obtener_autor(self):
        return self.datos_fijos[1]
    def __str__(self):
        estado = "Prestado" if self.prestado else "Disponible"
        return f"Título: {self.obtener_titulo()}, Autor: {self.obtener_autor()}, Categoría: {self.categoria}, ISBN: {self.isbn}, Estado: {estado}"
class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.libros_prestados = []
    def prestar_libro(self, libro):
        self.libros_prestados.append(libro)
    def devolver_libro(self, libro):
        if libro in self.libros_prestados:
            self.libros_prestados.remove(libro)
    def listar_libros_prestados(self):
        if not self.libros_prestados:
            return f"El usuario {self.nombre} no tiene libros prestados."
        resultado = f"Libros prestados a {self.nombre}:\n"
        for libro in self.libros_prestados:
            resultado += f"- {libro.obtener_titulo()} ({libro.isbn})\n"
        return resultado
    def __str__(self):
        return f"Usuario: {self.nombre}, ID: {self.id_usuario}"
class Biblioteca:
    def __init__(self, nombre):
        self.nombre = nombre
        self.libros = {}       # ISBN -> Libro
        self.usuarios = {}     # ID -> Usuario
        self.ids_usuarios = set()
    def anadir_libro(self, libro):
        if libro.isbn in self.libros:
            print(f"Error: Ya existe un libro con ISBN {libro.isbn}.")
        else:
            self.libros[libro.isbn] = libro
            print(f"Libro '{libro.obtener_titulo()}' añadido correctamente.")
    def quitar_libro(self, isbn):
        if isbn not in self.libros:
            print(f"Error: No existe un libro con ISBN {isbn}.")
        else:
            libro = self.libros[isbn]
            if libro.prestado:
                print("No se puede quitar un libro que está prestado.")
            else:
                del self.libros[isbn]
                print(f"Libro con ISBN {isbn} eliminado correctamente.")
    def registrar_usuario(self, usuario):
        if usuario.id_usuario in self.ids_usuarios:
            print(f"Error: El ID {usuario.id_usuario} ya está registrado.")
        else:
            self.usuarios[usuario.id_usuario] = usuario
            self.ids_usuarios.add(usuario.id_usuario)
            print(f"Usuario '{usuario.nombre}' registrado correctamente.")
    def dar_baja_usuario(self, id_usuario):
        if id_usuario not in self.ids_usuarios:
            print(f"Error: No existe un usuario con ID {id_usuario}.")
        else:
            usuario = self.usuarios[id_usuario]
            if usuario.libros_prestados:
                print("No se puede dar de baja al usuario porque tiene libros prestados.")
            else:
                del self.usuarios[id_usuario]
                self.ids_usuarios.remove(id_usuario)
                print(f"Usuario con ID {id_usuario} dado de baja correctamente.")
    def prestar_libro(self, isbn, id_usuario):
        if isbn not in self.libros:
            print(f"Error: No existe un libro con ISBN {isbn}.")
            return
        if id_usuario not in self.usuarios:
            print(f"Error: No existe un usuario con ID {id_usuario}.")
            return
        libro = self.libros[isbn]
        usuario = self.usuarios[id_usuario]
        if libro.prestado:
            print(f"El libro '{libro.obtener_titulo()}' ya está prestado.")
        else:
            libro.prestado = True
            usuario.prestar_libro(libro)
            print(f"Libro '{libro.obtener_titulo()}' prestado a {usuario.nombre}.")
    def devolver_libro(self, isbn, id_usuario):
        if isbn not in self.libros:
            print(f"Error: No existe un libro con ISBN {isbn}.")
            return
        if id_usuario not in self.usuarios:
            print(f"Error: No existe un usuario con ID {id_usuario}.")
            return
        libro = self.libros[isbn]
        usuario = self.usuarios[id_usuario]
        if libro in usuario.libros_prestados:
            libro.prestado = False
            usuario.devolver_libro(libro)
            print(f"Libro '{libro.obtener_titulo()}' devuelto correctamente por {usuario.nombre}.")
        else:
            print(f"El usuario {usuario.nombre} no tiene prestado ese libro.")
    def buscar_por_titulo(self, titulo):
        resultados = []
        for libro in self.libros.values():
            if libro.obtener_titulo().lower() == titulo.lower():
                resultados.append(libro)
        return resultados
    def buscar_por_autor(self, autor):
        resultados = []
        for libro in self.libros.values():
            if libro.obtener_autor().lower() == autor.lower():
                resultados.append(libro)
        return resultados
    def buscar_por_categoria(self, categoria):
        resultados = []
        for libro in self.libros.values():
            if libro.categoria.lower() == categoria.lower():
                resultados.append(libro)
        return resultados
    def listar_libros_prestados_usuario(self, id_usuario):
        if id_usuario not in self.usuarios:
            return f"No existe un usuario con ID {id_usuario}."
        return self.usuarios[id_usuario].listar_libros_prestados()
    def mostrar_catalogo(self):
        if not self.libros:
            print("La biblioteca no tiene libros registrados.")
        else:
            print(f"\nCatálogo de la biblioteca '{self.nombre}':")
            for libro in self.libros.values():
                print(libro)
if __name__ == "__main__":
    biblioteca = Biblioteca("Biblioteca Digital Universitaria")
    # Crear libros
    libro1 = Libro("Cien Años de Soledad", "Gabriel García Márquez", "Novela", "ISBN001")
    libro2 = Libro("Don Quijote de la Mancha", "Miguel de Cervantes", "Clásico", "ISBN002")
    libro3 = Libro("Python para Principiantes", "Juan Pérez", "Programación", "ISBN003")
    libro4 = Libro("Clean Code", "Robert C. Martin", "Programación", "ISBN004")
    libro6 = Libro("Estructuras de Datos en Python", "Michael T. Goodrich", "Programación", "ISBN006")
    biblioteca.anadir_libro(libro1)
    biblioteca.anadir_libro(libro2)
    biblioteca.anadir_libro(libro3)
    biblioteca.anadir_libro(libro4)
    biblioteca.anadir_libro(libro6)
    biblioteca.mostrar_catalogo()
    usuario1 = Usuario("Ana Torres", "U001")
    usuario2 = Usuario("Carlos Ruiz", "U002")
    biblioteca.registrar_usuario(usuario1)
    biblioteca.registrar_usuario(usuario2)
    biblioteca.prestar_libro("ISBN001", "U001")
    biblioteca.prestar_libro("ISBN003", "U001")
    biblioteca.prestar_libro("ISBN002", "U002")
    print()
    print(biblioteca.listar_libros_prestados_usuario("U001"))
    print(biblioteca.listar_libros_prestados_usuario("U002"))
    print("\nBúsqueda por título:")
    resultados = biblioteca.buscar_por_titulo("Clean Code")
    for libro in resultados:
        print(libro)
    print("\nBúsqueda por autor:")
    resultados = biblioteca.buscar_por_autor("Gabriel García Márquez")
    for libro in resultados:
        print(libro)
    print("\nBúsqueda por categoría:")
    resultados = biblioteca.buscar_por_categoria("Programación")
    for libro in resultados:
        print(libro)
    print()
    biblioteca.devolver_libro("ISBN001", "U001")
    print()
    print(biblioteca.listar_libros_prestados_usuario("U001"))
    biblioteca.dar_baja_usuario("U002")
    biblioteca.devolver_libro("ISBN002", "U002")
    biblioteca.dar_baja_usuario("U002")
    biblioteca.quitar_libro("ISBN004")
    biblioteca.mostrar_catalogo()
