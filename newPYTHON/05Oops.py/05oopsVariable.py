class Car:
    total_Car=0
    def __init__(self,brand,name):
        self.brand=brand
        self.name=name
        Car.total_Car+=1

    def fullName(self):
        return f"{self.brand} {self.name}"
    
class ElectricCar(Car):
    def __init__(self,brand,name,batterySize):
        super().__init__(brand,name) #Help to inheritate car methods,properties
        self.__batterySize=batterySize


myCar=ElectricCar("Tata","Nano","85kwh")
car=Car("Tata","Desire")

print(Car.total_Car)

