#!/bin/bash

# ==============================================================================
# SCRIPT DE AUTOMATIZACIÓN PARA LA APLICACIÓN CLIMÁTICA
# Objetivo: Menú interactivo para ejecutar las implementaciones de Python.
# Nota: Se usa 'python' en lugar de 'python3' para mayor compatibilidad en Windows/Git Bash.
# ==============================================================================

# Variables de color
VERDE='\033[0;32m'
ROJO='\033[0;31m'
NC='\033[0m' # No Color

# Función para mostrar el menú
mostrar_menu() {
    clear
    echo -e "${VERDE}====================================================${NC}"
    echo -e "${VERDE}  GESTOR DE ANÁLISIS CLIMÁTICO (Python + Bash)${NC}"
    echo -e "${VERDE}====================================================${NC}"
    echo "Seleccione el paradigma que desea ejecutar:"
    echo "1) Programación Tradicional (clima_tradicional.py)"
    echo "2) Programación Orientada a Objetos (clima_poo.py)"
    echo "0) Salir"
    echo -e "${VERDE}----------------------------------------------------${NC}"
    read -p "¿Opción elegida? (1, 2, o 0): " opcion
}

# Función para ejecutar el programa seleccionado
ejecutar_programa() {
    # Usamos 'python' en lugar de 'python3' para evitar el error 'no se encontr Python'
    if [ "$opcion" == "1" ]; then
        echo -e "\n${VERDE}*** Ejecutando Programación Tradicional... ***${NC}"
        winpty python clima_tradicional.py
    elif [ "$opcion" == "2" ]; then
        echo -e "\n${VERDE}*** Ejecutando Programación Orientada a Objetos (POO)... ***${NC}"
        winpty python clima_poo.py
    elif [ "$opcion" == "0" ]; then
        echo -e "\n${ROJO}Saliendo del gestor. ¡Hasta pronto!${NC}"
        exit 0
    else
        echo -e "\n${ROJO}Opción inválida. Intente de nuevo.${NC}"
        sleep 2
    fi
}

# --- LÓGICA PRINCIPAL ---

# 1. Bucle principal para mantener el menú abierto hasta que el usuario decida salir
while true; do
    mostrar_menu
    
    if [[ "$opcion" == "1" || "$opcion" == "2" || "$opcion" == "0" ]]; then
        ejecutar_programa
        
        # Después de la ejecución o si selecciona una opción válida
        if [ "$opcion" != "0" ]; then
            echo -e "\n${VERDE}--- TAREA FINALIZADA ---${NC}"
            read -p "¿Presione [Enter] para volver al menú...? "
        fi
    fi
done