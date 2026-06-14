#Funcion para registrar los datos de la mascota desde el teclado
def registrar_mascota():
    print("Ingrese los datos de la mascota:")
    nombre = input("Nombre: ")
    especie = input("Especie: ")
    raza = input("Raza: ")
#Validamos que la edad sea un numero entero
    while True:
        edad = int(input("Edad: "))
        if edad >= 0:
            break
        else:
            print("Por favor ingrese una edad valida")
    # Retornamos los datos en una tupla
    return nombre, especie, raza, edad
#Funcion para mostrar la informacion registrada de forma organizada
def mostrar_mascota(nombre, especie, raza, edad):
    print("\nDatos de la mascota:")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Raza: {raza}")
    print(f"Edad: {edad} años")
    print("¡Mascota registrada exitosamente!")
    
#Funcion principal para ejecutar el programa
def main():
    nombre, especie, raza, edad = registrar_mascota()
    mostrar_mascota(nombre, especie, raza, edad)
#Ejecucion del programa 
if __name__ == "__main__":
    main() 