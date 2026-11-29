
r = 10
def __sala__1_1():
    for i in  range(r):
        for j in range(r):
            if ((i > 2 and j in (4,5)) or 
                (i <= r - 2 and j in (4,5)) or 
                (j > 2 and i in (4,5)) or 
                (j <= r - 2 and i in (4,5)) 
            ):
                print(' ', end =' ')
            elif i < 2 or i >= r - 2 or j < 2 or j >= r - 2:
                print(' #', end ='')
            else:
                print(' ', end =' ')
        print()