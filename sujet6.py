from numpy import array

def crypt(M):
    global T
    if len(M) % 2 != 0:
        M = M+' '
    N = int(len(M)/2)
    T = array([str]*N)
    j = 0
    for i in range(N):
        T[i]= M[j]+M[j+1]
        j = j+2
    T2 = array([int]*(N*2))
    j = 1
    k = 0
    for i in range(0,N):
        T2[k]=(ord(T[i][0]))-65
        T2[j]=(ord(T[i][1]))-65
        k = k + 2
        j = j + 2
    for i in range(len(M)):
        if M[i] == " ":
            T2[i] = 26
    j = 1
    k = 0
    for i in range(0,N):
        T2[k]= ((T2[i]*11) + (3 * T2[i+1])) % 27
        T2[j]= ((T2[i]*7) + (4 * T2[i+1])) % 27
        k = k + 2
        j = j + 2
    '''j = 1
    k = 0
      for i in range(0,N):
        T[k]=chr(T2[i]+64)
        T[j]=chr(T2[i]+64)
        k = k + 2
        j = j + 2'''
    print(T)
    print(T2)
    
def valide(a):
    ok = True
    i = -1
    while not ok == False and not i == (len(a)-1):
        i = i + 1
        ok = ((('A' <= a[i] <= 'Z') or (a[i] == ' ')) and (len(a) % 2 == 0))
        if ok == True:
            r = True
        else:
            r = False
            ok = False
    return r
    

def saisie():
    x = (input("Saisir l'entier: "))
    while not valide(x):
        x = (input("Saisir l'entier : "))  
    return x
    
# pp
crypt(saisie())
