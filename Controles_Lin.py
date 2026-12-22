import os
from config import *

def espera():
    input(f"{Amarillo}Presiona Enter para continuar...{RESET}")
    

def elegir_opciones(opciones, titulo):
    posicion = 0
    while True:
        os.system("clear")  # Limpiar la pantalla en Linux
        print(titulo)
        for i, opcion in enumerate(opciones, start=1):
            print(f"Opciones: {i}. {opcion}")
        try:            
            posicion = int(input("Selecciona el número de tu respuesta: ").strip()) - 1
            if 0 <= posicion < len(opciones):
                break
            else:
                print(f"{Rojo}Error: Debes introducir un número entero válido.{RESET}")
                espera()
        except ValueError:
            print(f"{Rojo}Error: Debes introducir un número entero válido.{RESET}")
            espera()
    
    return posicion
        
