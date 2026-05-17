
import random
from configuracion import FILAS, COLUMNAS

def crear_tablero_vacio():
    """Genera un tablero completamente muerto (negro)."""
    return [[0 for _ in range(COLUMNAS)] for _ in range(FILAS)]

def crear_tablero_aleatorio():
    """Genera una matriz inicial aleatoria."""
    return [[random.choice([0, 1]) for _ in range(COLUMNAS)] for _ in range(FILAS)]

def contar_vecinos(tablero, f, c):
    """Cuenta los 8 vecinos usando bordes toroidales (efecto espejo)."""
    vecinos = 0
    for i in [-1, 0, 1]:
        for j in [-1, 0, 1]:
            if i == 0 and j == 0:
                continue
            if tablero[(f + i) % FILAS][(c + j) % COLUMNAS] == 1:
                vecinos += 1
    return vecinos

def siguiente_generacion(tablero_actual):
    """Calcula el estado del tablero en el siguiente ciclo aplicando las reglas."""
    nuevo_tablero = [[0 for _ in range(COLUMNAS)] for _ in range(FILAS)]
    hubo_cambios = False

    for f in range(FILAS):
        for c in range(COLUMNAS):
            vecinos = contar_vecinos(tablero_actual, f, c)
            
            if tablero_actual[f][c] == 1:
                if vecinos in [2, 3]:  # Supervivencia
                    nuevo_tablero[f][c] = 1
            else:
                if vecinos == 3:       # Nacimiento
                    nuevo_tablero[f][c] = 1
            
            if nuevo_tablero[f][c] != tablero_actual[f][c]:
                hubo_cambios = True

    return nuevo_tablero, hubo_cambios

def contar_celulas_vivas(tablero):
    """Devuelve el número total de células activas."""
    return sum(sum(fila) for fila in tablero)

# --- INYECCIÓN DE PATRONES HISTÓRICOS ---

def insertar_glider(tablero, f_ini=2, c_ini=2):
    """Dibuja un planeador (Glider) en las coordenadas especificadas."""
    # Forma del Glider (5 células vivas)
    coordenadas = [(f_ini, c_ini+1), (f_ini+1, c_ini+2), (f_ini+2, c_ini), (f_ini+2, c_ini+1), (f_ini+2, c_ini+2)]
    for f, c in coordenadas:
        if 0 <= f < FILAS and 0 <= c < COLUMNAS:
            tablero[f][c] = 1

def insertar_gosper_gun(tablero, f=5, c=5):
    """Dibuja el famoso Cañón de Gliders de Gosper (Generador infinito)."""
    puntos = [
        (f+4, c), (f+4, c+1), (f+5, c), (f+5, c+1), # Bloque izquierdo
        (f+4, c+10), (f+5, c+10), (f+6, c+10),
        (f+3, c+11), (f+7, c+11),
        (f+2, c+12), (f+8, c+12), (f+2, c+13), (f+8, c+13),
        (f+5, c+14),
        (f+3, c+15), (f+7, c+15),
        (f+4, c+16), (f+5, c+16), (f+6, c+16), (f+5, c+17), # Estructura izquierda del cañón
        (f+2, c+20), (f+3, c+20), (f+4, c+20),
        (f+2, c+21), (f+3, c+21), (f+4, c+21),
        (f+1, c+22), (f+5, c+22),
        (f, c+24), (f+1, c+24), (f+5, c+24), (f+6, c+24), # Estructura derecha del cañón
        (f+2, c+34), (f+3, c+34), (f+2, c+35), (f+3, c+35)  # Bloque derecho
    ]
    for pf, pc in puntos:
        if 0 <= pf < FILAS and 0 <= pc < COLUMNAS:
            tablero[pf][pc] = 1