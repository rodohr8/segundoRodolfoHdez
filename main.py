from superclase.equipoobra import Equipoobra
from subclases.mezcladoraconcreto import MezcladoraConcreto
from subclases.vibradorconcreto import VibradorConcreto

def main(): 
    
    mez=MezcladoraConcreto("Mezcladora de Concreto","EO001", "8L/h", "Operativo", "0.5 m3")
    print()
    print(mez)
    mez.iniciar()
    mez.mostrarInformacion()
    mez.mezclar()
    mez.detener()
    
    print("*******************************")
    
    vib=VibradorConcreto("Vibradora de Concreto", "EO002", "3L/h ", "Operativo " ,"120hz")
    print()
    print(vib)
    vib.iniciar()
    vib.mostrarInformacion()
    vib.vibrar()
    vib.detener()
    
     
        
        
if __name__ == '__main__': 
    main()
    