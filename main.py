import io
from contextlib import redirect_stdout
from sala1_1 import __sala__1_1
from sala1_0 import __sala__1_0
from sala0_1 import __sala__0_1
from sala2_1 import __sala__2_1
from sala3_1 import __sala__3_1
from sala1_2 import __sala__1_2

def __dibujar__(funcion, x , y):
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        funcion()

    for i, linea in enumerate(buffer.getvalue().splitlines()):
        print(f'\033[{y + i};{x}H', end='')

        for k in range(0,len(linea), 2):
            celda = linea[k:k + 2]
            if celda[1] == '#':
                print(f'\033[38;2;217;225;237;48;2;167;182;207m{celda}\033[0m', end='')
            else:
                print(celda, end='')

__dibujar__(__sala__1_1, 20, 12)
__dibujar__(__sala__0_1, 4, 12)
__dibujar__(__sala__1_0, 20, 4)
__dibujar__(__sala__2_1, 36, 12)
__dibujar__(__sala__3_1, 52, 12)
__dibujar__(__sala__1_2, 20, 20)
