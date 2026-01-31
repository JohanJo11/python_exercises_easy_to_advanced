#loja me zara

import random                                           

def hidhZarin():
    """
    kthen numra random nga 1 te 6
    """                                     
    return random.randint(1, 6)
#print(hidhZarin()) 

def nisLoja():
    hedhja = 0                                #counteri per numrin e hedhjeve                        
    rezultati = ""                            #string bosh per rezultatin

    while(True):                              #percaktojme nje infinite loop.Mund te dalim vetem me break 
        zar1 = hidhZarin()                    #hedhja e pare
        zar2 = hidhZarin()                    #hedhja e dyte
        hedhja += 1                           #rrisim nurmin e hedhjeve
        rezultati += f"Hedhja {hedhja}: {zar1}, {zar2}\n"  #shtojme hedhjen aktuale te rezultati 

        if (zar1 == 1 and zar2 == 2) or (zar1 == 4 and zar2 == 4):  #kushtet e humbjes
            rezultati += "Humbet!\n"
            break

        elif (zar1 == 3 and zar2 == 3) or (zar1 == 5 and zar2 == 5) or (zar1 == 6 and zar2 == 6):  #kushtet e fitores
            rezultati += "Fitore!\n"
            break

        else:                                     #loja vazhdon nqs kushtet nuk plotesohen
            rezultati += "Vazhdo...\n"

    return rezultati                              #kthejme rezultatin kur mbaron loopi

print(nisLoja())                                


    



