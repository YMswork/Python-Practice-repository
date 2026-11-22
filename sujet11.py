def pgcd(x, y):
    while y != 0:
        r = x % y
        x = y
        y = r
    return x
def equilibre(a):
    p = 0
    u = 0
    t = ''
    for i in range(0,len(a)):
        if a[i] != ' ':
            t = t + a[i]
        else:
            if t == '1':
                u = u + 1
            else:
                p = p+1
            t = ' '
    return p == u
def suiteUV(x):
    global chV
    global ch
    global i
    Um1 = x
    ch = ''
    chV= ''
    i = 0
    while not i == 30 and not (equilibre(chV) and ch != '')  :
        v = pgcd(i+2, Um1)
        Um1 = Um1 + v
        ch = ch + str(Um1) + ' '
        chV = chV + str(v) + ' '
        
        """Um1 = (Um1 + pgcd(i+2,Um1))
        ch = ch + str(Um1 + pgcd(i+2,Um1)) + ' '
        chV = chV + str(pgcd(i+2,Um1)) + ' '"""
        
        
        i = i+1
        
#pp
x = int(input('Donner x'))
while not 2<=x <=10:
    x = int(input('Donner x'))
suiteUV(x)
print(ch)
print(chV)
if equilibre(chV):
    print('equilibree apres ',i,' termes')
else:
    print('pas equilibree')