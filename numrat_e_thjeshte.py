#duhet te gjej numrat e thjeshte nga 1 te 10000
#ne fillim duhet te printoj numrat me loop dhe ti fus ne nje liste
           #iteratori i numrave
j=1           #nr i pare i thjeshte qe teston nese numrat jane te thjeshte apo jo ne loop    #numeron sa here qe gjejme nje pjestues  #lista e numrave
numratEThjeshte = [] #lista e numrave te thjeshte


while j<= 10000:                   #bredhim numrat
    counteri = 0                   #reset counteri sa here qe testojme j
    k = 2                          #fillojme nga 2 sepse 1 nuk na tregon gje 
    #while k<=10000:
    while k<=(int(j**0.5)+1):                 #bredhim k te numrat nga 2 deri te 10000
        if j%k==0:                 #kushti nqs j pjestohet me k 
            counteri=1
            break            #nje pjestues u gjet
        k+=1                       #provo pjestuesin tjeter 
    if counteri==0:                #nese eshte gjetur pjestuesi i duhur atehere j eshte i thjeshte printoje 
        #print(j)
        numratEThjeshte.append(j)  #shtoje te lista numrat e thjeshte
    j+=1                           #ec te numri tjeter ne loop
print(len(numratEThjeshte)) 





