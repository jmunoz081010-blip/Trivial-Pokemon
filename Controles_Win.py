import msvcrt
import os
from config import *

def espera():
    print(f"{Amarillo}Presiona cualquier tecla para continuar...{RESET}")
    msvcrt.getch()

def elegir_opciones(opciones, titulo):
    posicion = 0
    while True:
        os.system("cls")  # Limpiar la pantalla en Windows
        print(titulo)
        print("Usa las flechas arriba/abajo para moverte y Enter para seleccionar.")
        for i, opcion in enumerate(opciones):
            if i == posicion:
                print(f"> {opcion}")  # Opción seleccionada
            else:
                print(f"  {opcion}")
        tecla = msvcrt.getch()
        if tecla == b'\xe0':  # Tecla especial (flechas)
            tecla = msvcrt.getch()
            if tecla == b'H':  # Flecha arriba
                posicion = (posicion - 1) % len(opciones)
            elif tecla == b'P':  # Flecha abajo
                posicion = (posicion + 1) % len(opciones)
        elif tecla == b'\r':  # Enter
            return posicion
            
            
