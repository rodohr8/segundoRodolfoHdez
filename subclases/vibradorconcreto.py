from superclase.equipoobra import Equipoobra

class VibradorConcreto(Equipoobra):
    def __init__(self, nombre, identificador, consumocombustible, estado,frecuenciavibracion):
        super().__init__(nombre, identificador, consumocombustible, estado)
        self.frecuenciavibracion=frecuenciavibracion
        
        
    def __str__(self):
        return super().__str__() + " " + self.frecuenciavibracion
    
    def vibrar(self):
        print("El vibrador está compactando el concreto")