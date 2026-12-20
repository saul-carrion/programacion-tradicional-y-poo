# Sistema de gestión de mascotas - Programación tradicional
# Este programa utiliza variables y funciones, sin clases ni objetos.

def registrar_mascota():
    """Solicita por teclado los datos de una mascota y los devuelve."""
    print("\nREGISTRO DE MASCOTA")
    nombre = input("Ingrese el nombre: ").strip()
    especie = input("Ingrese la especie: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad en años: "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente.")
                continue
            break
        except ValueError:
            print("Ingrese una edad válida usando números enteros.")

    # Se devuelven los datos registrados mediante una tupla.
    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra de forma organizada la información registrada."""
    print("\n----- INFORMACIÓN DE LA MASCOTA -----")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} años")
    print("-------------------------------------")


# Función principal: coordina el registro y la presentación de los datos.
def main():
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


if __name__ == "__main__":
    main()