import requests
import random
import os

import sys #Para instalar librerías si no están instaladas
import subprocess #Para instalar librerías si no están instaladas
import importlib #Para recargar módulos después de instalar librerías
os.system("")

# Importar librerías necesarias
# --------------
try: #Instalar requests si no está instalada
    import requests
    print(f"{Verde}La librería 'requests' está instalada. \n {RESET}")
except ImportError:
    print(f"{Rojo}La librería 'requests' no está instalada. Instalando ahora... \n {RESET}")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "requests"])
    importlib.invalidate_caches()  # Leer la nueva instalación
    import requests



# Imports especiales
#--------------
if os.name == "nt":
    from Controles_Win import elegir_opciones, espera
else:
    from Controles_Lin import elegir_opciones, espera
from config import *
#Llamada a la api
def get_trivia_question(pokemon_id):
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}"
    try:
        response = requests.get(url, timeout=5)
        datos = response.json()

        nombre = datos['name'].capitalize()
        numero = datos['id']
        tipos = [tipos_pokemon[t["type"]["name"].capitalize()] for t in datos["types"]]

        return numero, nombre, tipos
    except Exception:
        print("Error al obtener los datos de la API.")
        return None, None, None
#Listas
tipos_pokemon = {
    "Normal": "Normal",
    "Fighting": "Lucha",
    "Flying": "Volador",
    "Poison": "Veneno",
    "Ground": "Tierra",
    "Rock": "Roca",
    "Bug": "Bicho",
    "Ghost": "Fantasma",
    "Steel": "Acero",
    "Fire": "Fuego",
    "Water": "Agua",
    "Grass": "Planta",
    "Electric": "Eléctrico",
    "Ice": "Hielo",
    "Psychic": "Psíquico",
    "Dragon": "Dragón",
    "Dark": "Siniestro",
    "Fairy": "Hada",
}
generaciones = [
    ("1.ª Generación", (1, 151)),
    ("2.ª Generación", (152, 251)),
    ("3.ª Generación", (252, 386)),
    ("4.ª Generación", (387, 493)),
    ("5.ª Generación", (494, 649)),
    ("6.ª Generación", (650, 721)),
    ("7.ª Generación", (722, 809)),
    ("8.ª Generación", (810, 905)),
    ("9.ª Generación", (906, 1025)),
    ("Todas", (1, 1025)),
]
#Datos Usuario
puntos = 0
gen = (1, 151)
#Prueba de pregunta
def trivia_pokemon():
    global puntos
    random_pokemon_id = random.randint(*gen)
    numero, nombre, tipos = get_trivia_question(random_pokemon_id)
    if nombre is not None and tipos is not None and numero is not None:
        titulo = (f"¿Cuál es el tipo del Pokémon con el nombre {Amarillo}{nombre}{RESET} de Pokédex {Amarillo}{numero}{RESET}?{RESET}")
        falsas = [t for t in tipos_pokemon.values() if t not in tipos]
        opciones = random.sample(falsas, 3) + [random.choice(list(tipos))]
        random.shuffle(opciones)
        respuesta = elegir_opciones(opciones, titulo)
        eleccion = opciones[respuesta]
                
        if eleccion in tipos:
            print(f"{Verde}¡Correcto!{RESET}")
            print(f"El Pokémon {nombre} es de tipo {', '.join(tipos)}.")
            puntos += 1
            print(f"{Verde}Se te ha sumado {Amarillo}1 {Verde}punto.{RESET}")
            print(f"{Verde}En total tienes {Amarillo} {puntos}{Verde} puntos.{RESET}")
        else:
            print(f"{Rojo}Incorrecto.{RESET}")
            print(f"El Pokémon {nombre} es de tipo {', '.join(tipos)}.")
            puntos -= 1
            print(f"{Rojo}Se te ha restado {Amarillo}1 {Rojo}punto.{RESET}")
            print(f"{Rojo}En total tienes {Amarillo} {puntos}{Rojo} puntos.{RESET}")
    else:
        print("API fallada")

#UI
def menu():
    global gen
    while True:
        opciones_menu = [
            "Jugar", 
            "Seleccionar modalidad", 
            "Ver puntuación", 
            "Salir"]
        
        respuesta = elegir_opciones(opciones_menu, titulo=(f"{Amarillo}¿Qué quieres hacer?{RESET}"))

        if respuesta == 0:
            print()
            trivia_pokemon()
            espera()
        elif respuesta == 1:
            nombres = [f"{nombre} ({inicio} - {fin})" for nombre, (inicio, fin) in generaciones]
            respuesta2 = elegir_opciones(nombres, titulo=f"{Amarillo}Escoge una generación o todas juntas.{RESET}")
            gen = generaciones[respuesta2][1]
            print(f"{Amarillo}Has seleccionado: {nombres[respuesta2]}.{RESET}")
            espera()
        elif respuesta == 2:
            print()
            print(f"{Verde}En total tienes {Amarillo}{puntos} {Verde}puntos.{RESET}")
            espera()
        elif respuesta == 3:
            print()
            print(f"{Rojo}Gracias por jugar.{RESET}")
            break
if __name__ == "__main__":
    menu()



