class Destino:
    def __init__(self, nombre, precio_base):
        self.nombre = nombre
        self.precio_base = precio_base

    def mostrar_info(self):
        return f"{self.nombre} - Precio: {self.precio_base}$"


class Reserva:
    def __init__(self, destino, num_personas):
        self.destino = destino
        self.num_personas = num_personas
        self.descuento = self.calcular_descuento()
        self.precio_final = self.calcular_precio_final()

    def calcular_descuento(self):
        if self.num_personas >= 10:
            return 30
        elif self.num_personas >= 5:
            return 20
        elif self.num_personas >= 3:
            return 10
        else:
            return 0

    def calcular_precio_final(self):
        precio_final_por_persona = self.destino.precio_base - self.descuento
        return precio_final_por_persona * self.num_personas

    def mostrar_reserva(self):
        precio_por_persona = self.destino.precio_base - self.descuento
        return (
            f"\n--- RESUMEN DE RESERVA ---\n"
            f"Destino: {self.destino.nombre}\n"
            f"Total personas: {self.num_personas}\n"
            f"Descuento aplicado: {self.descuento}$ por persona\n"
            f"Precio final por persona: {precio_por_persona}$\n"
            f"Costo total: {self.precio_final}$\n"
        )


class SistemaBuceo:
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

    def mostrar_destinos(self):
        print("\nDestinos disponibles para buceo:")
        for idx, destino in enumerate(self.destinos, start=1):
            print(f"{idx}. {destino.mostrar_info()}")

    def seleccionar_destino(self):
        while True:
            self.mostrar_destinos()
            try:
                opcion = int(input("Selecciona el número de tu destino (o 0 para salir): "))

                if opcion == 0:
                    print("¡Gracias por usar el sistema de reserva!")
                    return None

                if 1 <= opcion <= len(self.destinos):
                    return self.destinos[opcion - 1]
                else:
                    print("Opción inválida. Intenta nuevamente.")

            except ValueError:
                print("Entrada inválida. Debes ingresar un número.")


if __name__ == "__main__":
    sistema = SistemaBuceo()

    contador = True

    while contador:
        destino = sistema.seleccionar_destino()

        if destino is None:
            break

        try:
            num_personas = int(input("¿Cuántas personas se van a apuntar? "))

            if num_personas <= 0:
                print("El número de personas debe ser mayor a 0.")
                continue

            reserva = Reserva(destino, num_personas)
            print(reserva.mostrar_reserva())

        except ValueError:
            print("Entrada inválida. Debes ingresar un número.")

        contador = False
