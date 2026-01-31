#tabele shahu

def tabele_shahu(i,j):
    """
        i : rreshtat e tabeles 
        j : kolonat e tabeles
    """
    #guret e bardhe
    if i==0:
        if j==0 or j==7:
            return "♜"
        elif j==1 or j==6:
            return "♞"
        elif j==2 or j==5:
            return "♝"
        elif j==3:
            return "♛"
        elif j==4:
            return "♚"
    elif i==1:
        return "♟"
    elif i==6:              #Ushtaret e bardhe dhe te zinj
        return "♙"
    #guret e zinj
    elif i==7:
        if j==0 or j==7:
            return "♖"
        elif j==1 or j==6:
            return "♘"
        elif j==2 or j==5:
            return "♗"
        elif j==3:
            return "♕"
        elif j==4:
            return "♔"
        #printo tabelen e shahut pa gure
    elif (i+j) % 2 == 0:
        return "□"
    else:
        return "■" 

#te bejme nje funksion qe te printoje tabelen me while loop

def printo_tabelen():
    i = 0
    while i < 8:
        j = 0
        while j < 8:
            print(tabele_shahu(i, j), end=" ")
            j += 1
        print()  
        i += 1
printo_tabelen()


#levizjet qe ben kali i bardhe nga pozicioni fillestar g8,b8 : (f3,h3,c3,a3)
#levizjet qe ben kali i zi nga pozicioni fillestar :g1,b1 (f6,h6,c6,a6)

shkronjat = ["a","b","c","d","e","f","g","h"]
numrat = [1,2,3,4,5,6,7,8]

levizjet_fillestare_whiteKnight = {
        # Kuajt e bardhe
        'b1': ['a3', 'c3'],    # Kali majtas 
        'g1': ['f3', 'h3'],    # Kali djathtas
    }
levizjet_fillestare_blackKnight = {
         # Kuajt e zinj
        'b8': ['a6', 'c6'],    # Kali majtas
        'g8': ['f6', 'h6']     # Kali djathtas
    }


def levizje_te_lejuara_kale(i,j):
    """
        i (int): Indexi (0-7) i rreshtave
        j (int): Indexi (0-7) i kolonave
    """
shkronjat = shkronjat[j] #gjej shkronjen sipas kolones
numrat = numrat[i]  #gjej numrin sipas rreshtave
pozicioni = shkronjat + str(numrat) #formon pozicionin a6 ose c6,etj...

if pozicioni in levizjet_fillestare_whiteKnight:
    print("Kali i bardhe ne pozicionin",pozicioni,"mund te shkoje tek",levizjet_fillestare_whiteKnight[pozicioni])
elif pozicioni in levizjet_fillestare_blackKnight:
    print("Kali i zi ne pozicionin",pozicioni,"mund te shkoje tek",levizjet_fillestare_blackKnight[pozicioni])
else:
    print("Kali nuk leviz dot tek ai pozicion",pozicioni)

levizje_te_lejuara_kale(7,1) #kali i bardhe b1




    




        
        
