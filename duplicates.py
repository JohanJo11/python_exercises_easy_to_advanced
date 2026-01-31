lista = [1,2,3,3,4,4,5,6,7,7,7,8,8,2,3]

def remove_duplicates(lst):
    lista_pa_duplicate = []
    for i in lst:
        if i in lista_pa_duplicate:
            pass
        else:
            lista_pa_duplicate.append(i)
    return lista_pa_duplicate

#print(remove_duplicates(lista))

def find_duplicates(lst):
    lista_duplicata = []
    for i in range(0,len(lst)-1):                   # 0-11
        for j in range(i+1,len(lst)):          # j shikon numrin pasardhes 
            if lst[i] == lst[j] and lst[i] not in lista_duplicata:
                lista_duplicata.append(lst[i])
    return lista_duplicata

#print(find_duplicates(lista))

#Zgjidhja ime e gjate por funksionon ....
def count_duplicates(lst):
    m = 0                                  #count i duplicates                        
    n = 0                                  #count i jo duplicates
    no_duplicates = remove_duplicates(lst)
    all_duplicates = find_duplicates(lst)

    for num in lst:
        if num in all_duplicates:
            m+=1
            #print(f"Numra me duplicate : " , m)
        elif num in no_duplicates:
            n+=1
            #print(f"Numra pa duplicate : " , n)
    return m,n
            
#print(count_duplicates(lista))

#Zgjidhja e profes (me e mire)

def duplicates(lst):
    duplic = find_duplicates(lst)
    count = []
    #duplic=[3,4,7,8]
    for num in duplic:
        counter=0
        for i in lst:
            if num==i:
                counter+=1
        count.append(counter)
    return duplic,count

print(duplicates(lista))




        



