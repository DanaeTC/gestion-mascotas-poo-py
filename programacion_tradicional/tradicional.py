# programacion_tradicional/tradicional.py
# Sistema de gestión de mascotas utilizando variables y funciones (sin clases ni objetos).


def registrar_mascota():
    """Solicita por teclado los datos básicos de una mascota y los devuelve."""
    print("\n--- Registro de mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie (perro, gato, ave, etc.): ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad en años: "))
            if edad < 0:
                print("[!] La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("[!] Ingrese un número entero válido para la edad.")

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra de forma organizada la información registrada de la mascota."""
    print("\n=== Información de la mascota ===")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} años")


def main():
    print("=== SISTEMA DE GESTIÓN DE MASCOTAS (ENFOQUE TRADICIONAL) ===")
    cantidad = 2
    mascotas = []

    for i in range(1, cantidad + 1):
        print(f"\nMascota #{i}")
        datos = registrar_mascota()
        mascotas.append(datos)

    for nombre, especie, edad in mascotas:
        mostrar_mascota(nombre, especie, edad)


if __name__ == "__main__":
    main()