# main.py
import pygame
import sys
import random
import configuracion as config
import tablero as logica

# Inicialización de Pygame.
pygame.init()
pantalla = pygame.display.set_mode((config.ANCHO_VENTANA, config.ALTO_VENTANA))
pygame.display.set_caption("Game of Life: Tetris Color Edition")
reloj = pygame.time.Clock()

# Cargar tipografía integrada del sistema
try:
    fuente_ui = pygame.font.SysFont("Courier New", 14, bold=True)
except:
    fuente_ui = pygame.font.Font(None, 20)

def generar_color_vibrante():
    """Color aleatorio de celdas, solo para las vivas, las muertas son todas las negras"""
    return (random.randint(60, 255), random.randint(60, 255), random.randint(60, 255))

def dibujar_interfaz(pantalla, generacion, vivas, pausado, fps):
    
    # Fondo de la barra
    rect_ui = pygame.Rect(0, config.ALTO_TABLERO, config.ANCHO_VENTANA, 50)
    pygame.draw.rect(pantalla, config.COLOR_UI_FONDO, rect_ui)
    
    # Textos de variables
    txt_gen = fuente_ui.render(f"GENERACIÓN: {generacion:04d}", True, config.COLOR_TEXTO)
    txt_vivas = fuente_ui.render(f"CELDAS VIVAS: {vivas}", True, config.COLOR_TEXTO_VIVO)
    
    estado_str = "PAUSED" if pausado else "RUNNING"
    txt_estado = fuente_ui.render(f"STATUS: {estado_str}", True, config.COLOR_TEXTO_ESTADO)
    txt_vel = fuente_ui.render(f"SPEED: {fps} FPS", True, config.COLOR_TEXTO)
    
    # Leyenda de comandos rápidos
    txt_controles = fuente_ui.render("[SPACE]:Pausar/Correr  [R]:Aleatorio  [C]:Limpiar  [+/-]:Speed  [G]:Planeador  [H]:Cañon Planeador", True, (120, 120, 140))

    # Renderizar todo en la pantalla inferior
    pantalla.blit(txt_gen, (15, config.ALTO_TABLERO + 8))
    pantalla.blit(txt_vivas, (190, config.ALTO_TABLERO + 8))
    pantalla.blit(txt_estado, (340, config.ALTO_TABLERO + 8))
    pantalla.blit(txt_vel, (500, config.ALTO_TABLERO + 8))
    
    pantalla.blit(txt_controles, (15, config.ALTO_TABLERO + 28))

def main():
    tablero = logica.crear_tablero_aleatorio()
    color_celulas = generar_color_vibrante()
    
    generacion = 0
    fps = 10  
    ejecutando = True
    pausado = True  

    while ejecutando:
        reloj.tick(fps)
        
        # 1. GESTIÓN DE EVENTOS
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                ejecutando = False
                
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    pausado = not pausado
                elif evento.key == pygame.K_r:      # Reinicio aleatorio
                    tablero = logica.crear_tablero_aleatorio()
                    color_celulas = generar_color_vibrante()
                    generacion = 0
                elif evento.key == pygame.K_c:      # Limpiar pantalla 
                    tablero = logica.crear_tablero_vacio()
                    generacion = 0
                elif evento.key in [pygame.K_PLUS, pygame.K_KP_PLUS]: # Aumentar velocidad
                    fps = min(config.FPS_MAX, fps + 2)
                elif evento.key in [pygame.K_MINUS, pygame.K_KP_MINUS]: # Disminuir velocidad
                    fps = max(config.FPS_MIN, fps - 2)
                elif evento.key == pygame.K_g:      # Inyectar un Glider manual
                    logica.insertar_glider(tablero, 2, 2)
                elif evento.key == pygame.K_h:      # Inyectar Cañón Gosper manual
                    logica.insertar_gosper_gun(tablero, 5, 5)
                    
        # Interacción directa con el mouse (Dibujar y Borrar)
        click_izquierdo, _, click_derecho = pygame.mouse.get_pressed()
        if click_izquierdo or click_derecho:
            pos_x, pos_y = pygame.mouse.get_pos()
            if pos_y < config.ALTO_TABLERO: 
                c = pos_x // config.TAMANO_CELDA
                f = pos_y // config.TAMANO_CELDA

                tablero[f][c] = 1 if click_izquierdo else 0

        # 2. ACTUALIZACIÓN DE LA SIMULACIÓN
        if not pausado:
            nuevo_tablero, hubo_cambios = logica.siguiente_generacion(tablero)
            if hubo_cambios:
                tablero = nuevo_tablero
                generacion += 1
                color_celulas = generar_color_vibrante()  

        # 3. DIBUJO DE LA INTERFAZ GRÁFICA
        pantalla.fill(config.COLOR_FONDO_MUERTO)  # Células muertas siempre negras

        # Dibujar Cuadrícula y Células Vivas
        for f in range(config.FILAS):
            for c in range(config.COLUMNAS):
                rect_celda = pygame.Rect(c * config.TAMANO_CELDA, f * config.TAMANO_CELDA, config.TAMANO_CELDA, config.TAMANO_CELDA)
                
                if tablero[f][c] == 1:
                    # Dibujar bloque de color neón del ciclo
                    pygame.draw.rect(pantalla, color_celulas, rect_celda)
                 
                    pygame.draw.rect(pantalla, (0, 0, 0), rect_celda, 1)
                else:
                    # Líneas de la cuadrícula sobre el fondo negro
                    pygame.draw.rect(pantalla, config.COLOR_REJILLA, rect_celda, 1)

        # Dibujar barra inferior
        celulas_vivas = logica.contar_celulas_vivas(tablero)
        dibujar_interfaz(pantalla, generacion, celulas_vivas, pausado, fps)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()