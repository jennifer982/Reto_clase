#clase libro este presneta cada libro de la biblioteca 
class Libro:
    def __init__(self, codigo, titulo, autor):
        self.codigo = codigo #codigo unico del libro
        self.titulo = titulo #titulo dellibro
        self.autor = autor

#clase biblioteca maneja los libros disponibles y los prestamos 
class Biblioteca:
    def __init__(self):
        self.disponibles = [] #lista de libros disponibles 
        self.prestamos = [] #pila de libros prestados

##metodo para agregar un loibro a la lista de libros disponibles 
    def agregar_libro(self, libro):
        self.disponibles.append(libro)


##metodo para prestar un libro 
    def prestar_libro(self, codigo):
        for libro in self.disponibles:
            if libro.codigo == codigo:
                self.disponibles.remove(libro)
                self.prestamos.append(libro)
                print(f"Libro '{libro.titulo}' prestado.")
                return
        print("Libro no disponible.")##por si no se encuentra el libro 

#metodo p[ara devolucion de libro 
    def devolver_libro(self):
        if self.prestamos:
            libro = self.prestamos.pop()
            self.disponibles.append(libro)
            print(f"Libro '{libro.titulo}' devuelto.")
        else:
            print("No hay prestamos recientes.")

##metodo para mostrar todos los libros dispo
    def mostrar_disponibles(self):
        if not self.disponibles:
            print("No hay libros disponibles.")
            return
        print("Libros disponibles:")
        for libro in self.disponibles:
            print(f"- {libro.titulo} por {libro.autor} (Codigo: {libro.codigo})")

# creamos biblioteca y agregar algunos libros
biblioteca = Biblioteca()
biblioteca.agregar_libro(Libro(1, "Cien Anos de Soledad", "Gabriel Garcia Marquez"))
biblioteca.agregar_libro(Libro(2, "Don Quijote", "Miguel de Cervantes"))
biblioteca.agregar_libro(Libro(3, "La Sombra del Viento", "Carlos Ruiz Zafon"))

# interfaz interactiva en consola
while True:
    print("\n  Menu Biblioteca ")
    print("1. Mostrar libros disponibles")
    print("2. Prestar libro")
    print("3. Devolver libro")
    print("4. Salir")
    
    opcion = input("Elige una opcion: ")
    
    if opcion == "1":
        biblioteca.mostrar_disponibles() #muestra libros disponibles
    elif opcion == "2":
        codigo = int(input("Ingresa el codigo del libro a prestar: "))
        biblioteca.prestar_libro(codigo)#prestar libro por el codigo 
    elif opcion == "3":
        biblioteca.devolver_libro() #devolver el ultimo libro prestado 
    elif opcion == "4":
        print("Saliendo...")
        break
    else:
        print("Opcion no valida. Intenta de nuevo.") #opcion incorrecta 
