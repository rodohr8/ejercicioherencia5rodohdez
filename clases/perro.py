
from clases.animal import Animal
class Perro(Animal): 
    
    def __init__(self, especie,nombre,mordida): 
        super().__init__(especie,nombre) 
        self.mordida=mordida

    def __str__(self): 
        return super().__str__() + " " + self.mordida + ""
    
    def ladrar(self): 
        print("Ladrando")
       