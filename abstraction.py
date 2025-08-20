# abstraction means hiding the unwanted data and show the neccessary data


from abc import ABC, abstractmethod

class Vechicle(ABC):
    def __init__(self,make,model):
        self.make=make
        self.model=model
    @abstractmethod
    def start_engine(self):
        pass
    @abstractmethod
    def stop_engine(self):
        pass

class Car(Vechicle):
    def start_engine(self):
        return f'{self.make} {self.model} engine started.'
    def stop_engine(self):
        return f'{self.make} {self.model} engine stopped'
class Bike(Vechicle):
     def start_engine(self):
        return f'{self.make} {self.model} engine started.'
     def stop_engine(self):
        return f'{self.make} {self.model} engine stopped'
     
c=Car('toyato','corolla')
b=Bike('yamaha','fz')

print(c.start_engine())
print(c.stop_engine())
print(b.start_engine())
print(b.stop_engine())
