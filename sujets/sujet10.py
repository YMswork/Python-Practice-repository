from numpy import array


def nums(x,y):
    a = ''
    for i in range(x+1,y):
        a = a +str(i)+' '
    return a
def nb_nums(x,y):
    n = 0
    for i in range(x+1,y):
        n = n + 1
    return n

def saisirT():
    global n
    global T
    n = int(input("Saisir longeur du tab"))
    while not 2 <= n <= 10:
        n = int(input("Saisir longeur du tab"))
    T=array([int]*n)
    T[0] = int(input('saisissez la case '+str(0)))
    x = T[0]
    for i in range(1, n):
        T[i] = int(input('saisissez la case '+str(i)))
        while not T[i] > 0 or not x < T[i]:
            T[i] = int(input('saisissez la case '+str(i)))
        x = T[i]
    print(T)

def affiche():
    x = T[0]
    a= ''
    b = 0
    for i in range(1,n):
        a = a + nums(x,T[i])
        b = b + nb_nums(x,T[i])
        x = T[i]
    print("Les nb manquants:", a)
    print("Leur nombre:",b)
    
#pp
saisirT()
affiche()
