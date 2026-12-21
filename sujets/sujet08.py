def rela(x):
    global k
    n = 0
    k = 1
    while not n == x and not k == 5:
        k = k+1
        n = 0
        a = 0
        for i in range(len(str(x))):
            a =  int(str(x)[i])
            for j in range(k):
                a = a * int(str(x)[i])
            n = n + a
    return n == x

def saisie():
    x = int(input("Saisir l'entier vous souhaitez verifier: "))
    while not x > 0:
        x = int(input("Saisir l'entier vous souhaitez verifier: "))
    return x
def affiche(x):
    if rela(x):
        print('n=',x,' k=',k+1)
    else:
        print('ne verifie pas')
        
#pp

affiche(saisie())
    