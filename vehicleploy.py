
from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def cars(self):
        pass

class BMW(Vehicle):
    def cars(self,speed):
        self.speed = speed
        print(f"The BMW moves at {self.speed} km/h")
class Ferrari(Vehicle):
    def cars(self,speed):
        self.speed = speed
        print(f"The Ferrari moves at {self.speed} km/h")

bmw = BMW()
bmw.cars(150)   
ferrari = Ferrari()
ferrari.cars(200)

