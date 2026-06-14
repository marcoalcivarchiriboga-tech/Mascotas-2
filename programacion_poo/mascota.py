class Mascota:
    #constructor de la clase para inicializar los atributos 
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
    #metodo para mostrar la informacion de la mascota
    def mostrar_informacion(self):
        print("\n--- INFORMACION DE LA MASCOTA ---")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")
    #metodo para simular el sonido segun la especie de la mascota
    def hacer_sonido(self):
        #un condicional simple para hacer el comportamiento mas realista
        especie_clean = self.especie.lower()
        if "perro" in especie_clean:
            sonido = "¡Guau! ¡Guau!"
        elif "gato" in especie_clean:   
            sonido = "¡Miau! ¡Miau!"
        else:
            sonido = "¡hace un sonido desconocido!"
            
        print(f"{self.nombre} dice: {sonido}")
        