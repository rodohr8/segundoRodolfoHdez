
class Equipoobra(object):
    def __init__(self,nombre,identificador,consumocombustible,estado):
        self.nombre=nombre
        self.identificador =identificador
        self.consumocombustible=consumocombustible
        self.estado=estado
        
    def __str__(self):
        return self.nombre + " " + self.identificador + " " + self.consumocombustible + " " + self.estado
    
    
    def iniciar(self):
        print("Comenzando")
    
    def detener(self):
        print("Deteniendose")
        
    def mostrarInformacion(self):
        print("Mostrando Informacion")      