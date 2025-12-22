# ==============================================================================
# PROGRAMACIÓN ORIENTADA A OBJETOS (POO)
# Objetivo: Modelar el cálculo del promedio semanal usando una Clase.
# Conceptos POO Aplicados: Encapsulamiento, Clases y Métodos.
# ==============================================================================

# Definición de la Clase
class InformeClima:
    """
    Clase que representa un informe climático semanal. 
    Encapsula las temperaturas y los métodos para operarlas.
    """
    
    def __init__(self):
        """
        Constructor de la clase. Inicializa el atributo privado para 
        almacenar las temperaturas. Esto es parte del ENCAPSULAMIENTO.
        """
        self._temperaturas = [] # Atributo privado

    # Método para ingresar datos (interfaz con el usuario)
    def ingresar_datos_diarios(self):
        """
        Solicita al usuario las temperaturas y las almacena en el objeto.
        """
        print("--- INGRESO DE TEMPERATURAS DIARIAS (POO) ---")
        dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
        
        for dia in dias:
            while True:
                try:
                    temp_str = input(f"Ingrese la temperatura del {dia} (°C): ")
                    temperatura = float(temp_str)
                    self._temperaturas.append(temperatura)
                    break
                except ValueError:
                    print("Error: Por favor, ingrese un valor numérico válido.")

    # Método de Cálculo
    def calcular_promedio(self):
        """
        Calcula el promedio usando los datos internos (encapsulados) del objeto.
        Retorna: float - El promedio semanal.
        """
        datos = self._temperaturas
        if not datos:
            return 0.0
        
        suma_total = sum(datos)
        cantidad_dias = len(datos)
        return suma_total / cantidad_dias

    # Método de Presentación
    def mostrar_informe(self):
        """
        Muestra el informe completo, llamando al método de cálculo interno.
        """
        promedio = self.calcular_promedio()
        
        print("\n=============================================")
        print("        INFORME CLIMÁTICO SEMANAL (POO)")
        print("=============================================")
        print(f"Datos Registrados: {self._temperaturas}")
        print(f"Número de días: {len(self._temperaturas)}")
        print(f"PROMEDIO SEMANAL: {promedio:.2f} °C")
        print("=============================================")


# ==============================================================================
# LÓGICA PRINCIPAL (PUNTO DE ENTRADA DEL PROGRAMA)
# ==============================================================================
if __name__ == "__main__":
    # 1. Crear una instancia (Objeto) de la Clase InformeClima
    mi_informe = InformeClima()
    
    # 2. Utilizar los métodos del objeto para ingresar datos
    mi_informe.ingresar_datos_diarios()
    
    # 3. Utilizar los métodos del objeto para calcular y mostrar el resultado
    # La lógica de cálculo y presentación están "encapsuladas" en el objeto.
    mi_informe.mostrar_informe()