import random

#Klasa Deck

class Deck:
    def __init__(self):
        simbolet  = ['Zemer', 'Diamant', ' Spathi', 'Maç']
        vlerat = ['2', '3', '4', '5', '6', '7', '8', '9', '10','Fan', 'Mbretereshe', 'Mbret', 'As']
        
        self.letrat = []                #liste boshe per letrat
        i = 0                           #counteri i vlerave
        while i < len(vlerat):           
            j = 0                       #counteri i simboleve
            while j < len(simbolet):
                self.letrat.append((vlerat[i], simbolet[j]))   #shto ne liste vleren dhe simbolin e zgjedhur
                j += 1                                      #vazhdo te simboli tjeter(psh:nqs zgjidhet mbreti duhet te jete spathi,zemer,mac,diamant)
            i += 1                                          #vazhdo te vlera tjeter
        
        print(self.letrat)
        
        random.shuffle(self.letrat)                         #perziejme letrat

    
    #ndajme letrat nje nga nje 26 lojtari 1 26 lojtari 2

    def ndaj_letrat(self):
        """Hiq dhe kthe letren e siperme, ose asnje nese nuk ka më letra."""
        if self.letrat:                               #kontrollon nese ka letra ne pako
            return self.letrat.pop()                  #nese po, hiq letren e fundit ne liste(letra e siperme ne deck)
        else:                                         
            return None                               #nese nuk ka me letra mos bej gje
        

# Klasa Player

class Player:
    def __init__(self, emri):
        self.emri = emri       #krijojme emrin e lojtarit
        self.letrat = []       #krijojme listen bosh me letrat e lojtarit

    def shto_letren(self, letra):      #letra qe perzgjidhet nga deck lart merre dhe shtoje tek lista e lojtarit
        self.letrat.append(letra)

    def kthe_letrat(self):            #kthe listen me letra qe ka lojtari
        return self.letrat


# Klasa Game

class Game:
    def __init__(self):
        self.lista_e_vlerave = ['2', '3', '4', '5', '6', '7', '8', '9', '10',
                               'Fan', 'Mbretereshe', 'Mbret', 'As']                 #krijo listen e vlerave te rendituara per krahasim
        self.pako = Deck()                                                         
        self.lojtari1 = Player("Lojtari 1")                                        
        self.lojtari2 = Player("Lojtari 2")
        self.piket1 = 0                          #piket fillestare te lojtarit 1
        self.piket2 = 0                          #piket fillestare te lojtarit 2
        self.ndaj_letrat()                       #ndajme letrat 

    def ndaj_letrat(self):
        while self.pako.letrat:                    #ndajme letrat derisa te mbarojne
            letra1 = self.pako.ndaj_letrat()       #lojtari 1 merr nje leter nga pakoja
            if letra1:                             #nese ekziston si leter
                self.lojtari1.shto_letren(letra1)  #shtoje te deku i lojtarit 1

            letra2 = self.pako.ndaj_letrat()
            if letra2:
                self.lojtari2.shto_letren(letra2)

    def play(self):
        i = 0                                     #counteri per roundet e lojes
        letrat1 = self.lojtari1.kthe_letrat()     #marrim listen e letrave te lojtarit 1
        letrat2 = self.lojtari2.kthe_letrat()     #marrim listen e letrave te lojtarit 2

        print("Loja filloi!\n")           
        while i < len(letrat1):                   #luajme raundet derisa te mbarojne letrat e lojtareve
            # Marrim letren e lojtarit 1 dhe lojtarit 2 për raundin i
            karta1 = letrat1[i]
            karta2 = letrat2[i]

            vlera1 = self.lista_e_vlerave.index(karta1[0])       #funksioni index percakton vleren(psh 9,10,Mbret,etj) 
            vlera2 = self.lista_e_vlerave.index(karta2[0])

            print(f"Raundi {i + 1}:")                            #printo raundin 1 dhe me rradhe
            print(f"  Lojtari 1 luan: {karta1}")
            print(f"  Lojtari 2 luan: {karta2}")

            if vlera1 > vlera2:                                 #krahasojme vlerat dhe ai qe ka indexin me te madh fiton
                self.piket1 += 1
                print("  ➤ Lojtari 1 fiton raundin!\n")
            elif vlera2 > vlera1:
                self.piket2 += 1
                print("  ➤ Lojtari 2 fiton raundin!\n")
            else:                                             
                print("  ➤ Barazim!\n")                           
 
            i += 1                                           #kalo te raundi tjeter

        self.shfaq_rezultatin()                             

    def shfaq_rezultatin(self):
        print("Loja përfundoi!")
        print(f"Piket e Lojtarit 1: {self.piket1}")
        print(f"Piket e Lojtarit 2: {self.piket2}")

        if self.piket1 > self.piket2:
            print("🏆 Lojtari 1 është fituesi!")
        elif self.piket2 > self.piket1:
            print("🏆 Lojtari 2 është fituesi!")
        else:
            print("🤝 Loja përfundoi në barazim!")

# ================================
# Krijojme objektet
lojra = Game()
lojra.play()