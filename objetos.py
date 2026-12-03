def __personaje__(x,y):
    print(f"\033[33m\033[{y};{x}H@\033[0m", end="", flush=True)

def __cofre__():
    print('C ')

def __ezqueleto__():
    print('E ')

def __pocion__():
    print('P ')
    
def __arana__():
    print('A ')

def __hud_vida__(vida, x, y):
    print(f"\033[41;97m\033[{y};{x}HVIDA: {vida}\033[0m", end="", flush=True)

def __hud_oro__(oro, x, y):
    print(f"\033[38;2;255;215;0m\033[{y};{x}HORO: {oro}\033[0m", end="", flush=True)

def __hud_controles__(x,y):
    print(f"\033[37m\033[{y};{x}HMover: W, A, S, D Salir : Q \033[0m", end="", flush=True)