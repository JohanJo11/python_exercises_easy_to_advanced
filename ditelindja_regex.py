import re

user = input("Shkruaj daten dhe oren (DD/MM/YYYY HH:MM:SS): ")          #kerko te dhenat nga useri
   
data = re.findall(r"\d+", user)                                      #gjej te gjitha grupet me digits nga inputi i userit dhe ktheji ne liste            
data = data[0]

if len(data) != 14:                                                      #kushti per te bere kontrollouar grupet e numrave 
    print("Duhet të jenë 6 grupe numrash (DD MM YYYY HH MM SS).")
    print(data)
else:
    dita    = int(data[0:1])                                              #konverto strings ne integer
    muaji  = int(data[2:3])
    viti  = int(data[4:5])
    ora   = int(data[6:7])
    minuta = int(data[8:9])
    sekonda = int(data[10:11])

    if dita < 1 or dita > 31:                                          #validimi
        print("Dita duhet te jete 1–31.")
    elif muaji < 1 or muaji > 12:
        print("Muaji duhet të jete 1–12.")
    elif viti < 1900 or viti > 2025:
        print("Viti duhet të jete midis 1900 dhe 2025.")
    elif ora < 0 or ora > 23:
        print("Ora duhet të jete 0–23.")
    elif minuta < 0 or minuta > 59:
        print("Minutat duhet të jene 0–59.")
    elif sekonda < 0 or sekonda > 59:
        print("Sekondat duhet te jene 0–59.")
    else:
        print("Valid!")

#shembull :  10/03/1987  21:58:32