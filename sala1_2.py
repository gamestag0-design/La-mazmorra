r = 10

def __sala__1_2():
    for i in  range(r):
        for j in range(r):
            if (
                (i <= r - 3 and j in (4,5)) # Arriba
                ):
                print(' ', end =' ')
            elif i < 2 or i >= r - 2 or j < 2 or j >= r - 2:
                print(' #', end ='')
            else:
                print(' ', end =' ')
        print()