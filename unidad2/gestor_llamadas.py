

# Clase para representar una llamada
class Llamada:
    def __init__(self, numero, hora, duracion):
        self.numero = numero
        self.hora = hora
        self.duracion = duracion

    def __str__(self):
        return f"Numero: {self.numero}, Hora: {self.hora}, Duracion: {self.duracion} seg"


# Clase para manejar la lista de llamadas
class GestorLlamadas:
    def __init__(self):
        self.llamadas = []  # guardamos las llamadas en una lista (como pila)

    def agregar_llamada(self, numero, hora, duracion):
        llamada = Llamada(numero, hora, duracion)
        self.llamadas.append(llamada)  # guardamos al final de la lista
        print("Llamada guardada con exito.")

    def ver_llamadas(self):
        if not self.llamadas:
            print("No hay llamadas perdidas.")
        else:
            print("\n--- Lista de llamadas perdidas ---")
            for i, llamada in enumerate(self.llamadas, start=1):
                print(f"{i}. {llamada}")

    def borrar_ultima(self):
        if not self.llamadas:
            print("No hay llamadas para borrar.")
        else:
            ultima = self.llamadas.pop()  # .pop() quita el ultimo elemento (pila)
            print(f"Se borro la ultima llamada: {ultima}")

    def buscar_por_numero(self, numero):
        # Buscamos todas las llamadas que coincidan con el numero
        encontradas = [ll for ll in self.llamadas if ll.numero == numero]
        if encontradas:
            print("\nLlamadas encontradas:")
            for llamada in encontradas:
                print(llamada)
        else:
            print("No se encontro ninguna llamada con ese numero.")


# menu principal
def menu():
    gestor = GestorLlamadas()

    while True:
        print("\n   Gestor de Llamadas Perdidas  ")
        print("1. Agregar llamada")
        print("2. Ver llamadas")
        print("3. Borrar ultima llamada")
        print("4. Buscar llamada por numero")
        print("5. Salir")

        opcion = input("Elige una opcion: ")

        if opcion == "1":
            numero = input("Numero: ")
            hora = input("Hora (HH:MM): ")
            duracion = input("Duracion (segundos): ")
            gestor.agregar_llamada(numero, hora, duracion)

        elif opcion == "2":
            gestor.ver_llamadas()

        elif opcion == "3":
            gestor.borrar_ultima()

        elif opcion == "4":
            num = input("Numero a buscar: ")
            gestor.buscar_por_numero(num)

        elif opcion == "5":
            print("Saliendo del gestor...")
            break

        else:
            print("Opcion no valida. Intenta de nuevo.")


if __name__ == "__main__":
    menu()
