import io
import os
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
print("\033[2J\033[?25l", end='')  

paredes = set()

vida = 20
oro = 0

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

__hud_vida__(vida , 0 , 0)
__hud_oro__(oro, 10 , 0)
__hud_controles__(45,0)
__dibujar__(__sala__1_1, 20, 12)
__dibujar__(__sala__0_1, 4, 12)
__dibujar__(__pocion__,10, 16)
__dibujar__(__ezqueleto__, 14, 15)
__dibujar__(__ezqueleto__, 14, 18) 
__dibujar__(__sala__1_0, 20, 4)
__dibujar__(__cofre__, 28, 8)
__dibujar__(__sala__2_1, 36, 12)
__dibujar__(__arana__,45, 16)
__dibujar__(__sala__3_1, 52, 12)
__dibujar__(__arana__,63, 15)
__dibujar__(__arana__,63, 18)
__dibujar__(__sala__1_2, 20, 20)
__dibujar__(__ezqueleto__, 28, 23)
__dibujar__(__cofre__, 32, 25)

__mover_personaje__(28,15, paredes)

__dibujar__(__personaje__, 28,15)

print(f'\033[1;1H{os.get_terminal_size()}', end='', flush=True)

input()

