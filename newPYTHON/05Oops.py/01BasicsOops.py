class Car:
    def __init__(self,brand,name):
        self.brand=brand
        self.name=name

    def fullName(self):
        return f"{self.brand} {self.name}"
    
myCar=Car("Tata","Nano")    
print(myCar.brand)
print(myCar.fullName())