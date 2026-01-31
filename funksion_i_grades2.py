#funksion i grades se dyte qe merr 3 parametra(a,b,c) dhe gjen vlera qe kenaqin ekuacionin

import math

def funksion(a,b,c):
    if a==0:
        x = -c / b   #bx+c=0
        return "Ekuacion linear | Zgjidhja eshte ", x
    else:
        dallori = b**2 - 4*a*c
        if dallori < 0:
            return "Nuk ka zgjidhje reale"
        elif dallori == 0:
             x = (-b+math.sqrt(b**2-4*a*c))/(2*a)
             return "Ekziston nje zgjidhje ", x
        else:
            x1 = (-b+math.sqrt(b**2-4*a*c))/(2*a)
            x2 = (-b-math.sqrt(b**2-4*a*c))/(2*a)
            return "Ka dy zgjidhje ", x1 , " dhe " , x2

print(funksion(1,5,6)) #ka dy zgjidhje
print(funksion(1,4,4)) #(x+2)**2 = 0 , x=-2 , ka nje zgjidhje
print(funksion(1,2,5)) #nuk ka zgjidhje, dallori negativ
print(funksion(0,2,4)) #ekuacion linear 2x+4=0 , x=-2 


            
            

