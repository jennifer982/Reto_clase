class Jugador: ##clase jugador representa a cada jugador del juego
    def __init__(self, nombre):
        self.nombre = nombre
        self.acciones = []  # Pila de acciones especiales


    ##metodo para agregar una accion especial a la pila
    def agregar_accion(self, accion):
        self.acciones.append(accion)
        print(f"Accion '{accion}' agregada a {self.nombre}.")
    #metodo para ejecutar la accion especial si existe 
    def ejecutar_accion(self):
        if self.acciones:
            accion = self.acciones.pop()#se ejecuta la ultima accion agregada
            print(f"{self.nombre} ejecuta accion especial: {accion}")
        else:
            print(f"{self.nombre} no tiene acciones especiales. Turno normal.")

#clase juego maneja la llista de jugadores y los turnos
class Juego:
    def __init__(self):
        self.jugadores = [] #lista de jugadofres en orden de turno

    #aghrega un jugador a la lista del juego
    def agregar_jugador(self, jugador):
        self.jugadores.append(jugador)

    #muestra la lista de turnos
    def mostrar_turnos(self):
        print("Orden de turnos:")
        for idx, jugador in enumerate(self.jugadores, start=1):
            print(f"{idx}. {jugador.nombre}")

    #juega un turno completo de todos los jugadores 
    def jugar_turno(self):
        for jugador in self.jugadores:
            print(f"\nTurno de {jugador.nombre}:")
            jugador.ejecutar_accion()

# crea juego y jugadores
juego = Juego()
juego.agregar_jugador(Jugador("Alice"))
juego.agregar_jugador(Jugador("Bob"))
juego.agregar_jugador(Jugador("Charlie"))

# interfaz en consola
while True:
    print("\n  Menu Juego  ")
    print("1. Mostrar orden de turnos")
    print("2. Agregar accion especial a un jugador")
    print("3. Jugar un turno")
    print("4. Salir")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        juego.mostrar_turnos()#muestra la lista de jugadores en orden de turno 
    elif opcion == "2":
        juego.mostrar_turnos()
        idx = int(input("Elige el numero del jugador: ")) - 1
        if 0 <= idx < len(juego.jugadores):
            accion = input("Ingresa la accion especial: ")
            juego.jugadores[idx].agregar_accion(accion)#agrega accion a la pila del jugador
        else:
            print("Jugador no valido.")
    elif opcion == "3":
        juego.jugar_turno()#ejecuta un  turno para todos los jugadoresn 
    elif opcion == "4":
        print("Saliendo del juego...")
        break
    else:
        print("Opcion no valida. Intenta de nuevo.")
