import random
import re

#krijimi i listave per cdo karakter,numer,simbol tek e tek
karakteret_lowercase = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
karakteret_uppercase = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
numrat = ["0","1","2","3","4","5","6","7","8","9"]
simbolet = ["_" , "!" ,"£" ,"$" ,"%","&"]

#lista e plote e te gjitha karaktereve + perzierja me random.shuffle()
all = karakteret_lowercase + karakteret_uppercase + numrat + simbolet
                                   
random.shuffle(all)       #e panevojshme thjesht testim...
#print(all)

#lista bosh e password + prova me random.choice()
password = []
lista_e_pass = [
    random.choice(karakteret_lowercase),    # garanton se do te kete te pakten nje shkronje lowercase
    random.choice(karakteret_uppercase),    
    random.choice(numrat),                  
    random.choice(simbolet),
]
password.extend(lista_e_pass)
#print(password)

#loopi i cili do pyese perdoruesin rreth gjatesise te pass qe deshiron
#nqs nuk zgjedh nje do te behet ne menyre rastesore(12-20)
while True:
    perdoruesi = input("Vendosni gjatesine e passwordit (12-20): ")
    numrat_e_lejuar = [12,13,14,15,16,17,18,19,20]
    pass_length = None
    if (perdoruesi == ""):
        pass_length = int(random.choice(numrat_e_lejuar))
        print("Do te perdor gjatesine ", pass_length)
        break
    elif (int(perdoruesi) >=12 and int(perdoruesi) <=20):
        pass_length = perdoruesi
        print("Do te perdor gjatesine ", pass_length)
        break
    else:
        print("Gabim: Numri duhet te jete midis 12 dhe 20. Provoni perseri.")

#loopi i cili do te shtoje karaktere random tek lista e passwordit deri sa te arrije gjatesine e percaktuar
while True:
    if len(password) == int(pass_length):
        break                             # dil nga loopi kur arrihet gjatesia e percaktuar
    
    password.extend(random.choice(all))  #shto nje karakter random nga lista all deri sa te arrihet lengthi qe duam(pass fillestar nis me 4 karaktere)
    #print(password)      
    # 
    #                 
#kthim nga liste ne string
password = "".join(password)
#print(password)

#verifikimi i fjalekalimit final te gjeneruar me ane te regex

length = r".{12,}"
shkronja_upper = r"[A-Z]"
shkronja_lower = r"[a-z]"
num = r"[0-9]"
special_char = r"[_!£\$%&]"

u_gjet_lengthi = re.findall(length,password)
u_gjet_shkronja_upper = re.findall(shkronja_upper,password)
u_gjet_shkronja_lower = re.findall(shkronja_lower,password)
u_gjet_num = re.findall(num,password)
u_gjet_special_char = re.findall(special_char,password)

print(u_gjet_lengthi)
print(u_gjet_shkronja_upper)
print(u_gjet_shkronja_lower)
print(u_gjet_num)
print(u_gjet_special_char)

if u_gjet_lengthi and u_gjet_shkronja_upper and u_gjet_shkronja_lower and u_gjet_num and u_gjet_special_char:
    print("Fjalekalimi i gjeneruar eshte:", password)
else:
    print("Provoni perseri")