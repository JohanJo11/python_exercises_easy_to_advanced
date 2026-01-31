class Car:             

    wheels = 4               #class variables are defined outside the constructor(allows to share data among all objs from that class)  
    num_cars = 0        

    def __init__(self, make, model, year, color):

        self.make = make
        self.model = model
        self.year = year
        self.color = color     #instance variables are defined inside the constructor
        Car.num_cars +=1


    def drive(self):
        print("The car is driving")
    
    def stop(self):
        print("The car is stopping")



    