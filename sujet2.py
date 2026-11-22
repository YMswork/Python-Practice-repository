from numpy import array

def siverif(a):
    ok = True
    i = -1
    while not ok == False and not i == (len(a)-1):
        i = i + 1
        ok = ((('A' <= a[i] <= 'Z') or (a[i] == ' ')) and (a != "") and (len(a) <= 20)) 
        if ok == True:
            r = True
        else:
            r = False
            ok = False
    return r

def voy(b):
    x= 0
    for i in range(0,len(b)):
        if b[i] in ['A','O','U','Y','I','E']:
            x = x+1
    return x
    

def saisieT():
    global N
    global T
    N = int(input('Saisir N: '))
    while not 2 <= N <= 25:
        N = int(input('Saisir N: '))
    T = array([str]*N)
    for i in range(N):
        T[i] = input('Saisir case '+str(i))
        while not siverif(T[i]) == True:
            T[i] = input('Saisir case '+str(i))

#pp
saisieT()
m = 0
y=voy(T[0])
for i in range(1, N-1):
    if y <= voy(T[i]):
        y = voy(T[i])
        m2 = m
        m = T[i]
if voy(m) == voy(m2):
    print(m,' ',m2)
else:
    print(m)
    
    




    