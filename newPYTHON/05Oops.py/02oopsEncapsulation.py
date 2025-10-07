class Car:
    def __init__(self,brand,name):
        self.brand=brand
        self.name=name

    def fullName(self):
        return f"{self.brand} {self.name}"
    
class ElectricCar(Car):
    def __init__(self,brand,name,batterySize):
        super().__init__(brand,name) #Help to inheritate car methods,properties
        self.__batterySize=batterySize

 # Getter method to access the private variable
    def getBatterySize(self):
        return self.__batterySize
    
# Setter method to modify the private variable
    def setBatterySize(self, newSize):
        self.__batterySize = newSize    

myCar=ElectricCar("Tata","Nano","85kwh")
print(myCar.__batterySize) #Will give error bcoz private to access it use getter