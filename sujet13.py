from numpy import array

def choixp(a):
    p = int(input('Donnez un entier P inf a la longeur des noms: '))
    while not p < a and not 0 <= p <= 9:
        p = int(input('Donnez un entier P plus court que la longeur des noms'))
    return p
def concat(T,x,p):
    a = ''
    for i in range(x):
        a = a + T[i][p]
    return a
        
def switchsp(a):
    s = ''
    i = 0
    j = len(a)
    while not j == i:
        j = j - 1
        if not i == j:
            s = s + a[j] + a[i]
            i = i + 1
        else:
            s = s + a[j]
    return s

def affichage(T, n):
    pr = pr = 'Les ' + str(n) + ' propositions a utiliser sont: '
    for i in range(n):
        pr = pr + T[i] + ' - '
    print(pr)


def spirale(T,n):
    a = concat(T,n,choixp(len(T[1])))
    TP = array([str]*n)
    TP[0] = a
    for i in range(1, n):
        TP[i] = switchsp(TP[i-1])
    affichage(TP, n)


def verif(a):
    ok = True
    i = -1
    while not ok == False and not i == (len(a)-1):
        i = i + 1
        ok = ('A' <= a[i] <= 'Z') and (len(a) == 10)
        if ok == True:
            r = True
        else:
            ok = False
    return ok     



#pp
N = int(input("Donner le nombre de produits: "))
while not 3 <= N <= 20:
    N = int(input("Donner le nombre de produits: "))
Nom = array([str]*N)
for i in range(0,N):
    Nom[i] = input("Donner le nom du produit numero" + str(i+1) + " : ")
    while not verif(Nom[i]):
        Nom[i] = input("Donner le nom du produit numero" + str(i+1) + " : ")
spirale(Nom, N)

        