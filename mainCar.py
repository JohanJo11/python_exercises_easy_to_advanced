from car import Car

car_1 = Car("Benz","C Class",2006,"Black")
car_2 = Car("Benz","C Class",2006,"Black")
car_3 = Car("Benz","C Class",2006,"Black")
car_4 = Car("Benz","C Class",2006,"Black")
car_5 = Car("Benz","C Class",2006,"Black")

print(car_1.make)
print(car_1.model)
print(car_1.year)
print(car_1.color)
print(Car.wheels)   #class variable
print(Car.num_cars)

car_1.drive()
car_1.stop()
