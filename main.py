# https://www.youtube.com/watch?v=qyJomdyjyvM
import pygame
import random

pygame.init()
LARGO, ALTO = 1920, 1080
RESOLUCION = (LARGO, ALTO)
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
OCULTAR_NUMEROS = pygame.USEREVENT + 1

pantalla = pygame.display.set_mode(RESOLUCION)
fuente = pygame.Font(None, 200)
tam_x, tam_y = fuente.render('0', True, NEGRO).get_size()


class Texto:
    def __init__(self, texto):
        self.superifice = fuente.render(texto, True, BLANCO)
        tam_x, tam_y = self.superifice.get_size()
        x = LARGO // 2 - tam_x // 2
        y = ALTO // 2 - tam_y // 2
        self.posicion = (x, y)

    def dibujar(self):
        global pantalla
        pantalla.blit(self.superifice, self.posicion)


class Numero:
    def __init__(self, numero, posicion):
        self.numero = numero
        self.x, self.y = posicion
        self.superficie = fuente.render(str(numero), True, BLANCO)
        self.rect = pygame.Rect(self.x - (tam_y - tam_x) // 2, self.y, tam_y, tam_y)

    def dibujar(self, ocultar=False):
        global pantalla
        if ocultar:
            pygame.draw.rect(pantalla, BLANCO, self.rect)
        else:
            pantalla.blit(self.superficie, (self.x, self.y))


texto_victoria = Texto("Has ganado")
texto_derrota = Texto("Has perdido")


def generar_numeros(espaciado=60):
    posiciones_numeros = []
    numeros = []
    for numero in range(1, 10):
        while True:
            x = random.randint(tam_y, LARGO - tam_y - espaciado)
            y = random.randint(tam_y, ALTO - tam_y - espaciado)

            # comprobar que no choca con otros números
            colision = False
            for posicion in posiciones_numeros:
                x_otro, y_otro = posicion

                if (abs(x_otro - x) <= tam_y + espaciado and abs(y_otro - y) <= tam_y + espaciado):
                    colision = True

            if not colision:
                posiciones_numeros.append((x, y))
                numeros.append(Numero(numero, (x, y)))
                break

    return numeros


def reset():
    global numero_actual, numeros, ocultar, estado
    estado = 0  # 0 -> neutro 1 -> ganado 2 -> perdido
    numero_actual = 1
    numeros = generar_numeros()

    pygame.time.set_timer(OCULTAR_NUMEROS, 5000)
    ocultar = False


reset()

while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            exit()
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_q:
                pygame.quit()
                exit()
        elif evento.type == OCULTAR_NUMEROS:
            ocultar = True

        elif evento.type == pygame.MOUSEBUTTONDOWN:
            if evento.button == pygame.BUTTON_LEFT:
                if ocultar and estado == 0:
                    raton_x, raton_y = pygame.mouse.get_pos()

                    for numero in numeros:
                        if (
                            numero.rect.x <= raton_x <= numero.rect.x + numero.rect.width
                            and numero.rect.y <= raton_y <= numero.rect.y + numero.rect.height
                        ):
                            if numero.numero != numero_actual:
                                estado = 2
                            elif len(numeros) <= 1:
                                estado = 1
                            else:
                                numeros.remove(numero)
                                numero_actual += 1
                elif estado != 0:
                    # reiniciar juego
                    reset()

    pantalla.fill(NEGRO)
    if estado == 2:
        texto_derrota.dibujar()
    elif estado == 1:
        texto_victoria.dibujar()
    elif estado == 0:
        for numero in numeros:
            numero.dibujar(ocultar)

    pygame.display.flip()
