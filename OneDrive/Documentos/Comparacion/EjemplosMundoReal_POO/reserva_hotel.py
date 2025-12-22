# ==============================================================================
# EJEMPLO DEL MUNDO REAL: SISTEMA DE RESERVAS DE HOTEL
# Conceptos aplicados: Clases, Objetos, Atributos y Métodos.
# ==============================================================================

class Habitacion:
    """Representa una habitación individual en el hotel."""
    def __init__(self, numero, tipo, precio_noche):
        self.numero = numero
        self.tipo = tipo
        self.precio_noche = precio_noche
        self.esta_ocupada = False

    def __str__(self):
        estado = "Ocupada" if self.esta_ocupada else "Disponible"
        return f"Hab {self.numero} ({self.tipo}) - ${self.precio_noche}/noche - [{estado}]"

class Hotel:
    """Gestiona el conjunto de habitaciones y las operaciones de reserva."""
    def __init__(self, nombre):
        self.nombre = nombre
        self.habitaciones = []

    def agregar_habitacion(self, habitacion):
        """Añade un objeto Habitacion a la lista del hotel."""
        self.habitaciones.append(habitacion)

    def realizar_reserva(self, numero_hab):
        """Busca una habitación por número y la marca como ocupada."""
        for hab in self.habitaciones:
            if hab.numero == numero_hab:
                if not hab.esta_ocupada:
                    hab.esta_ocupada = True
                    print(f"✅ Reserva exitosa: Habitación {numero_hab} reservada en {self.nombre}.")
                    return True
                else:
                    print(f"❌ Error: La habitación {numero_hab} ya está ocupada.")
                    return False
        print(f"❌ Error: No se encontró la habitación {numero_hab}.")
        return False

    def mostrar_estado(self):
        """Muestra la lista de todas las habitaciones y su disponibilidad."""
        print(f"\n--- ESTADO ACTUAL DE: {self.nombre} ---")
        for hab in self.habitaciones:
            print(hab)

# ==============================================================================
# INTERACCIÓN DEL MUNDO REAL
# ==============================================================================
if __name__ == "__main__":
    # 1. Creamos el objeto principal: El Hotel
    mi_hotel = Hotel("Hotel Paraíso")

    # 2. Creamos objetos de tipo Habitacion
    hab1 = Habitacion(101, "Simple", 50)
    hab2 = Habitacion(202, "Doble", 85)
    hab3 = Habitacion(303, "Suite", 150)

    # 3. Agregamos las habitaciones al hotel
    mi_hotel.agregar_habitacion(hab1)
    mi_hotel.agregar_habitacion(hab2)
    mi_hotel.agregar_habitacion(hab3)

    # 4. Mostramos el inventario inicial
    mi_hotel.mostrar_estado()

    # 5. Simulamos procesos de reserva
    print("\n--- Procesando Solicitudes ---")
    mi_hotel.realizar_reserva(101)  # Reserva exitosa
    mi_hotel.realizar_reserva(101)  # Intento de reserva de habitación ya ocupada
    mi_hotel.realizar_reserva(500)  # Habitación inexistente

    # 6. Mostramos el estado final del hotel
    mi_hotel.mostrar_estado()