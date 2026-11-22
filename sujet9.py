def facteurs(n):
    a = ''
    i = 2
    while n > 1:
        if n % i == 0:
            n = n // i
            if a.find(str(i)) == -1:
                a = a + str(i)
        else:
            i = i +1
    print(a)
    return a

def homogene(x,y):
    if x == y:
        print('Homogenes')
    else:
        print('pas homogenes')
        
def saisie(a):
    n = int(input("Saisissez l'entier natuel "+str(a)))
    while not n > 1:
        if n == 1:
            print("1 n'a pas de facteurs premiers")
            n = int(input("Saisissez l'entier natuel "+str(a)))
        else:
            n = int(input("Saisissez l'entier natuel "+str(a)))
    return n
#pp
homogene(facteurs(saisie(1)),facteurs(saisie(2)))