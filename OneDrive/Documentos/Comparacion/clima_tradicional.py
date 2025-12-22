# ==============================================================================
# PROGRAMACIÓN TRADICIONAL (PROCEDURAL)
# Objetivo: Calcular el promedio semanal de temperaturas utilizando funciones.
# ==============================================================================

# 1. Función de Entrada de Datos
def obtener_temperaturas_diarias():
    """
    Solicita al usuario ingresar las temperaturas para 7 días de la semana.
    Retorna: list[float] - Una lista con las 7 temperaturas.
    """
    print("--- INGRESO DE TEMPERATURAS DIARIAS ---")
    temperaturas = []
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    
    for dia in dias:
        while True:
            try:
                # Solicitar la temperatura para el día actual
                temp_str = input(f"Ingrese la temperatura del {dia} (°C): ")
                temperatura = float(temp_str)
                temperaturas.append(temperatura)
                break
            except ValueError:
                # Manejo de errores si el usuario ingresa algo que no es un número
                print("Error: Por favor, ingrese un valor numérico válido.")
    
    return temperaturas

# 2. Función de Cálculo
def calcular_promedio_semanal(datos_temperatura):
    """
    Calcula el promedio de una lista de temperaturas.
    Parámetros:
        datos_temperatura (list[float]): Lista de temperaturas diarias.
    Retorna: float - El promedio de las temperaturas.
    """
    # Verificar si la lista no está vacía para evitar división por cero
    if not datos_temperatura:
        return 0.0
    
    suma_total = sum(datos_temperatura)
    cantidad_dias = len(datos_temperatura)
    promedio = suma_total / cantidad_dias
    
    return promedio

# 3. Función de Presentación de Resultados
def mostrar_informe(temperaturas, promedio):
    """
    Imprime un informe estructurado con los datos y el promedio.
    """
    print("\n=============================================")
    print("        INFORME CLIMÁTICO SEMANAL")
    print("=============================================")
    print(f"Datos Registrados: {temperaturas}")
    print(f"Número de días: {len(temperaturas)}")
    print(f"PROMEDIO SEMANAL: {promedio:.2f} °C")
    print("=============================================")


# ==============================================================================
# LÓGICA PRINCIPAL (PUNTO DE ENTRADA DEL PROGRAMA)
# ==============================================================================
if __name__ == "__main__":
    # Obtener los datos (Llamada a la función de entrada)
    temperaturas_semana = obtener_temperaturas_diarias()
    
    # Calcular el promedio (Llamada a la función de cálculo)
    promedio_final = calcular_promedio_semanal(temperaturas_semana)
    
    # Mostrar el resultado (Llamada a la función de salida)
    mostrar_informe(temperaturas_semana, promedio_final)