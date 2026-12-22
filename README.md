# ⚡ Trivia Pokémon CLI en Python

¡Bienvenido a mi trivia Pokémon! Es un juego por consola donde te muestro el nombre y el número de Pokédex de un Pokémon al azar, y tú tienes que adivinar cuál es su tipo. Los datos se obtienen en tiempo real desde una API.

## ✨ Características Principales

- 🌐 **Datos en tiempo real:** Se conecta a [PokeAPI](https://pokeapi.co/) para obtener un Pokémon aleatorio en cada pregunta.
- 🎯 **Preguntas de opción múltiple:** 4 opciones por pregunta, una correcta y tres falsas, mezcladas al azar.
- 🔢 **Selección de generación:** Juega con una generación concreta (de la 1.ª a la 9.ª) o con todas a la vez.
- 🏆 **Sistema de puntos:** Sumas 1 punto por acierto y restas 1 por fallo. Puedes consultar tu puntuación desde el menú.
- 🇪🇸 **Tipos en español:** Los tipos de la API (inglés) se traducen automáticamente (Fire → Fuego, Grass → Planta...).
- 🎮 **Controles adaptados al sistema:** En Windows te mueves con las flechas ↑ ↓ y Enter; en Linux y Mac eliges escribiendo el número de la opción.
- 🎨 **Interfaz con colores:** Mensajes formateados con colores en consola.
- 🛡️ **Validación de errores:** Control de entradas inválidas y de fallos de conexión con la API.

## 🛠️ Tecnologías y Librerías Utilizadas

- **Python 3.x**
- `requests` (para las peticiones HTTP a PokeAPI)
- Librerías nativas de Python: `os`, `random`, `msvcrt` (solo Windows)

## 🎮 Cómo se juega

1. Elige **Jugar** en el menú.
2. Verás el nombre y número de Pokédex de un Pokémon.
3. Elige entre 4 opciones cuál es uno de sus tipos.
4. Acierto: +1 punto. Fallo: -1 punto.
5. Si quieres cambiar la dificultad, usa **Seleccionar modalidad** y elige una generación.

## 🚀 Instalación y Uso

1. **Descarga el proyecto directamente en tu Escritorio:**

   - **En Windows (PowerShell o CMD):**
     ```bash
     cd "$env:USERPROFILE\Desktop"
     git clone https://github.com/jmunoz081010-blip/Trivial-Pokemon.git
     cd Trivial-Pokemon
     ```

   - **En Mac o Linux:**
     ```bash
     cd ~/Desktop
     git clone https://github.com/jmunoz081010-blip/Trivial-Pokemon.git
     cd Trivial-Pokemon
     ```

2. **Ejecuta el programa:**
   ```bash
   py Prueba_Trivial.py
   ```

> ⚠️ Necesitas conexión a Internet, porque los Pokémon se piden a la API en cada pregunta.

## 📂 Estructura

- `Prueba_Trivial.py`: código principal del juego.
- `Controles_Win.py`: navegación con flechas para Windows.
- `Controles_Lin.py`: navegación por número para Linux y Mac.
- `config.py`: códigos de colores compartidos.

Los cuatro archivos deben estar en la misma carpeta.

## 🔮 Próximas mejoras

- Guardar la puntuación en un archivo para conservarla entre sesiones.
- Preguntas de otros tipos (habilidades, evoluciones...).
