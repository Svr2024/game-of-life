# configuracion.py

# Dimensiones de la pantalla
ANCHO_VENTANA = 900
ALTO_VENTANA = 650  # 50px extra abajo para la barra de la UI
ALTO_TABLERO = 600

TAMANO_CELDA = 20  # Tamaño del bloque tipo Tetris
COLUMNAS = ANCHO_VENTANA // TAMANO_CELDA
FILAS = ALTO_TABLERO // TAMANO_CELDA

FPS_MIN = 2
FPS_MAX = 30

# Colores estáticos
COLOR_FONDO_MUERTO = (0, 0, 0)       # Células muertas siempre negras
COLOR_REJILLA = (20, 20, 25)         # Líneas tenues para la cuadrícula
COLOR_UI_FONDO = (10, 10, 18)        # Fondo de la barra inferior
COLOR_TEXTO = (240, 240, 250)        # Blanco brillante para etiquetas
COLOR_TEXTO_VIVO = (0, 255, 120)     # Verde neón para células vivas
COLOR_TEXTO_ESTADO = (0, 195, 255)   # Azul cian para el estado