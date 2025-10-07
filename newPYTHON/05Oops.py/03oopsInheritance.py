class Car:
    def __init__(self,brand,name):
        self.brand=brand
        self.name=name

    def fullName(self):
        return f"{self.brand} {self.name}"
    
class ElectricCar(Car):
    def __init__(self,brand,name,batterySize):
        super().__init__(brand,name) #Help to inheritate car methods,properties
        self.batterySize=batterySize

    
myCar=ElectricCar("Tata","Nano","85kwh")
print(myCar.batterySize)    
print(myCar.fullName())
