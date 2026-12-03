from objetos import __personaje__
import msvcrt

def __leer_tecla__():
    tecla = msvcrt.getwch().lower()

    if tecla == 'w':
        return 'arriba'
    elif tecla == 's':
        return 'abajo'
    elif tecla == 'a':
        return 'izquierda'
    elif tecla == 'd':
        return 'derecha'
    elif tecla == 'q':
        return 'salir'
    
    return None

def __borrar_personaje__(x, y):
    print(f'\033[{y};{x}H ', end='', flush=True)

def __mover_personaje__(x,y, paredes, eventos, enemigos):
    __personaje__(x, y)
    while True:

        nx, ny = x, y
        tecla = __leer_tecla__()
        if tecla == 'arriba':
            ny -= 1
        elif tecla == 'abajo':
            ny += 1
        elif tecla == 'izquierda':
            nx -= 1
        elif tecla == 'derecha':
            nx += 1
        elif tecla == 'salir':
            break

        nx = max(1, nx)
        ny = max(1, ny)

        if (nx, ny) in enemigos:
            enemigos[(nx, ny)]()

        elif (nx, ny) != (x,y) and (nx , ny) not in paredes:
            __borrar_personaje__(x,y)
            x, y = nx, ny
            __personaje__(x, y)

            if (x,y) in eventos:
                eventos[(x,y)]()
                
    return x, y