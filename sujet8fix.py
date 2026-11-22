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
def affiche(x):
    if rela(x):
        print('n=',x,'verifie et k=',k+1)
        
#pp
for i in range(1000,10000):
    affiche(i)
    
