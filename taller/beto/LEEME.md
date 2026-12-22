# Beto, el repartidor «no sabo» (corto 3D en Blender)

Muñecos 3D de cabeza cuadrada, 1080×1920 reales. Todo es código propio.

1. `voz.py`: guion y voces (Beto = Liam, Bruno = Callum, fantasma = Bill). Deja `tiempos.json`.
2. `cara.py` (ojos y boca), `lib.py` (formas), `gente.py` (personajes), `mundo.py` (lugares y objetos).
3. `tomas.py`: lista de tomas atadas a las palabras. `escenas.py`: qué pasa en cada toma.
4. `hoja.py carpeta 0 1`: muestra de cada toma. `todo.sh carpeta python carpeta_registro`: render a 12 cuadros por segundo, por tandas; se puede cortar y seguir.
5. `sonido.py` (música y efectos) y `montar.py carpeta salida.mp4` (cámara, brillo y subtítulos, 30 cuadros por segundo).

Necesita `pip install bpy skia-python opencv-python-headless pillow fonttools`, `xvfb` y `mesa-vulkan-drivers`.
Música: "Sneaky Snitch" Kevin MacLeod (incompetech.com), CC BY 4.0.
