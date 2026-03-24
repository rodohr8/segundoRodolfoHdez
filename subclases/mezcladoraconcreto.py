from superclase.equipoobra import Equipoobra

class MezcladoraConcreto(Equipoobra):
    def __init__(self, nombre, identificador, consumocombustible, estado,capacidadtambor):
        super().__init__(nombre, identificador, consumocombustible, estado)
        self.capacidadtambor=capacidadtambor
        
        
    def __str__(self):
        return super().__str__() + " " + self.capacidadtambor
    
    def mezclar(self):
        print("La mezcladora está preparando concreto")