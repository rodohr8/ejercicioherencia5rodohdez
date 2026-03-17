from clases.animal import Animal
from clases.gato import Gato
from clases.perro import Perro
from clases.pez import Pez

def main(): 

        pz= Pez("Pez","Ruben","Triangulares")
        print()
        print("*******************************")
        print(pz)
        pz.respirar()
        pz.nadar()
        
        pr= Perro("Perro","Toby", "Fuerte" )
        print()
        print("*******************************")
        print(pr)
        pr.respirar()
        pr.ladrar()
        
        gt=Gato("Gato","Junior","Lenta")
        print()
        print("*******************************")
        print(gt)
        gt.respirar()
        gt.maullar()
        
if __name__ == '__main__': 
    main()