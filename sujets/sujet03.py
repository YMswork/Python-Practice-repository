def harshad(a):
    x = 0
    for i in range(len(str(a))):
        x = x + int(str(a)[i])
    r = a%x == 0
    return r
def saisINT():
    global n
    global m
    n = int(input('Saisir n'))
    while not n >= 100:
        n = int(input('Saisir n'))
    m = int(input('Saisir m'))
    while not m > n:
        n = int(input('Saisir m'))
def affiche(n,m):
    for i in range(n,m):
        if harshad(i) == True:
            print(i)
        
#pp
saisINT()
affiche(n,m)
