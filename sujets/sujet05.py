from numpy import array

def sioblong(x):
    R = False
    i = 0
    while not R == True and not i == x-1:
            i = i + 1
            R = (x == (i * (i+1)))
    return R

def saisieT():
    global N
    global T
    N = int(input('Saisir N: '))
    while not 2 <= N <= 10:
        N = int(input('Saisir N: '))
    T = array([int]*N)
    for i in range(N):
        T[i] = int(input('Saisir case '+str(i)))
        while not T[i]>0:
            T[i] = int(input('Saisir case '+str(i)))

def affiche():
    for i in range(N):
        if sioblong(T[i]):
            print(T[i])
            
#pp

saisieT()
affiche()
    