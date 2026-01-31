class Hotel():
    def __init__(self,emri,vendodhja,nr_i_dhomave):
        
        self.emri =emri
        self.vendodhja = vendodhja
        self.nr_i_dhomave = nr_i_dhomave
    
    def ndrroNumrin(self,new_dhomat):
        
        self.nr_i_dhomave = new_dhomat


x = Hotel("Plaza","Tirane",190)
x.ndrroNumrin(200)
print(x.nr_i_dhomave)

        