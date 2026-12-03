import io
import os
import random
from contextlib import redirect_stdout
from controles import __leer_tecla__, __mover_personaje__
from objetos import __personaje__, __cofre__,__pocion__, __ezqueleto__, __arana__, __hud_oro__, __hud_vida__, __hud_controles__
from sala1_1 import __sala__1_1
from sala1_0 import __sala__1_0
from sala0_1 import __sala__0_1
from sala2_1 import __sala__2_1
from sala3_1 import __sala__3_1
from sala1_2 import __sala__1_2

filas = os.get_terminal_size().lines
print('\033[2J\033[?25l', end='')  

paredes = set()
estado = {'vida': 10, 'oro': 0}
eventos = {}
enemigos = {}

vida = 10

def __dibujar__(funcion, x , y, *args):
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        funcion(*args)

    for i, linea in enumerate(buffer.getvalue().splitlines()):
        print(f'\033[{y + i};{x}H', end='')

        for k in range(0,len(linea), 2):
            celda = linea[k:k + 2].ljust(2)
            if celda[1] == '#':
                paredes.add((x + k, y + i))
                paredes.add((x + k + 1, y + i))
                print(f'\033[38;2;217;225;237;48;2;167;182;207m{celda}\033[0m', end='')
            elif celda[0] == '@':
                print(f'\033[33m{celda}\033[0m', end='')
            elif celda[0] == 'C':
                print(f'\033[38;2;160;106;75m{celda}\033[0m', end='')
            elif celda[0] == 'H':
                print(f'\033[37m{celda}\033[0m', end='')
            elif celda[0] == 'P':
                print(f'\033[38;2;217;63;75m{celda}\033[0m', end='')
            elif celda[0] == 'A':
                print(f'\033[38;2;131;81;189m{celda}\033[0m', end='')
            else:
                print(celda, end='')
    print(end='', flush=True)

def colocar(funcion, x, y, evento):
    __dibujar__(funcion, x, y)

    def una_vez():
        evento()
        del eventos[(x, y)]

    eventos[(x, y)] = una_vez

def evento_cofre():
    estado['oro'] += 10
    __hud_oro__(estado['oro'], 10, 0)

def evento_pocion():
    estado['vida'] = (estado['vida'] + 10)
    __hud_vida__(estado['vida'], 0, 0)

def colocar_enemigo(funcion, x, y, vida, prob=1):
    __dibujar__(funcion, x, y)
    enemigo = {'vida': vida}

    def golpear():
        enemigo['vida'] -= 1
        if enemigo['vida'] <= 0:
            print(f'\033[{y};{x}H  ', end='', flush=True)
            del enemigos[(x, y)]
            del enemigos[(x + 1, y)]
        elif random.random() < prob:
            dano = random.randint(1, 3)
            estado['vida'] = max(0, estado['vida'] - dano)
            __hud_vida__(estado['vida'], 0, 0)

            if estado['vida'] == 0:                            
                print(f'\033[{filas - 1};1H\033[41;97m GAME OVER \033[0m\033[?25h')
                raise SystemExit

    enemigos[(x, y)] = golpear
    enemigos[(x + 1, y)] = golpear


filas = os.get_terminal_size().lines


__dibujar__(__sala__1_1, 20, 12)
__dibujar__(__sala__0_1, 4, 12)
__dibujar__(__sala__1_0, 20, 4)
__dibujar__(__sala__2_1, 36, 12)
__dibujar__(__sala__3_1, 52, 12)
__dibujar__(__sala__1_2, 20, 20)


colocar(__cofre__, 28, 8, evento_cofre)
colocar(__cofre__, 32, 25, evento_cofre)
colocar(__pocion__, 10, 16, evento_pocion)

colocar_enemigo(__arana__, 45, 16, vida=2, prob=0.5)
colocar_enemigo(__arana__, 63, 15, vida=2, prob=0.5)
colocar_enemigo(__arana__, 63, 18, vida=2, prob=0.5)
colocar_enemigo(__ezqueleto__, 28, 23, vida=3, prob=0.5)
colocar_enemigo(__ezqueleto__, 14, 15, vida=3, prob=0.5)
colocar_enemigo(__ezqueleto__, 14, 18, vida=3, prob=0.5)


__hud_controles__(45,0)

x, y = __mover_personaje__(28, 15, paredes, eventos, enemigos)

__dibujar__(__personaje__, 28,15)


print(f'\033[1;1H{os.get_terminal_size()}', end='', flush=True)
input()

