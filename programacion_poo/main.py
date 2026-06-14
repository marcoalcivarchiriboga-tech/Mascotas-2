#Importamos la clase Mascota desde el archivo Mascota.py
from mascota import Mascota

def main():
    #creacion del primer objeto (Instancia 1)
    mascota1 = Mascota("Firulais", "Perro", 5)
    
    #creacion del segundo objeto (Instancia 2)
    mascota2 = Mascota("Michi", "Gato", 3)
    
    #Ejecucion de metodos para segunda mascota
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()

#bloque estandar de ejecucion del programa
if __name__ == "__main__":
    main()
