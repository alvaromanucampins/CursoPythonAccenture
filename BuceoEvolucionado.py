# ==============================
# MODELO (LÓGICA DE NEGOCIO)
# ==============================

class Destino:
    def __init__(self, nombre, precio_base):
        self.nombre = nombre
        self.precio_base = precio_base

    def calcular_precio(self):
        return self.precio_base

    def mostrar_info(self):
        return f"{self.nombre} - Precio base: {self.precio_base}$"


class DestinoPremium(Destino):
    def __init__(self, nombre, precio_base, suplemento):
        super().__init__(nombre, precio_base)
        self.suplemento = suplemento

    def calcular_precio(self):
        return self.precio_base + self.suplemento

    def mostrar_info(self):
        return f"{self.nombre} (Premium) - Precio base: {self.calcular_precio()}$"


class Reserva:
    def __init__(self, destino, num_personas):
        self.destino = destino
        self.num_personas = num_personas
        self.descuento = self.calcular_descuento()
        self.total = self.calcular_total()

    def calcular_descuento(self):
        if self.num_personas >= 10:
            return 30
        elif self.num_personas >= 5:
            return 20
        elif self.num_personas >= 3:
            return 10
        return 0

    def calcular_total(self):
        precio_unitario = self.destino.calcular_precio() - self.descuento
        return precio_unitario * self.num_personas

    def resumen(self):
        return (
            f"\n--- RESERVA ---\n"
            f"Destino: {self.destino.nombre}\n"
            f"Personas: {self.num_personas}\n"
            f"Descuento: {self.descuento}$ por persona\n"
            f"Total: {self.total}$\n"
        )


# ==============================
# SISTEMA (GESTIÓN)
# ==============================

class SistemaReservas:
    def __init__(self):
        self.destinos = [
             Destino("Maldivas", 120),
            Destino("Islas Galápagos", 250),
            Destino("Isla Guadalupe", 500),
            Destino("Isla del Coco", 600),
            Destino("Mar Rojo", 70),
            Destino("Gran Agujero Azul", 250),
            Destino("North Horn", 200),
            Destino("Richelieu Rock", 120),
            Destino("SS Yongala", 250),
            Destino("Isla de Malapascua", 70)
        ]
        self.reservas = []

    def listar_destinos(self):
        for i, destino in enumerate(self.destinos, 1):
            print(f"{i}. {destino.mostrar_info()}")

    def crear_reserva(self, indice_destino, num_personas):
        destino = self.destinos[indice_destino]
        reserva = Reserva(destino, num_personas)
        self.reservas.append(reserva)
        return reserva

    def listar_reservas(self):
        if not self.reservas:
            print("No hay reservas registradas.")
        for reserva in self.reservas:
            print(reserva.resumen())


# ==============================
# INTERFAZ (CONSOLA)
# ==============================

class InterfazConsola:
    def __init__(self):
        self.sistema = SistemaReservas()

    def mostrar_menu(self):
        print("\n==== SISTEMA DE RESERVAS DE BUCEO ====")
        print("1. Ver destinos")
        print("2. Hacer reserva")
        print("3. Ver reservas")
        print("0. Salir")

    def ejecutar(self):
        while True:
            self.mostrar_menu()
            opcion = input("Selecciona una opción: ")

            if opcion == "1":
                self.sistema.listar_destinos()

            elif opcion == "2":
                self.sistema.listar_destinos()
                try:
                    indice = int(input("Selecciona destino: ")) - 1
                    personas = int(input("Número de personas: "))
                    reserva = self.sistema.crear_reserva(indice, personas)
                    print(reserva.resumen())
                except:
                    print("Error en los datos introducidos.")

            elif opcion == "3":
                self.sistema.listar_reservas()

            elif opcion == "0":
                print("Saliendo del sistema...")
                break

            else:
                print("Opción inválida.")


# ==============================
# MAIN
# ==============================

if __name__ == "__main__":
    app = InterfazConsola()
    app.ejecutar()
