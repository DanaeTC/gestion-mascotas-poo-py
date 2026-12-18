# programacion_poo/main.py
# Crea objetos de la clase Mascota y ejecuta sus métodos.

from mascota import Mascota


def main():
    print("=== SISTEMA DE GESTIÓN DE MASCOTAS (POO) ===\n")

    # Creación de al menos dos objetos de la clase Mascota
    mascota1 = Mascota("Tovias", "Perro", 3)
    mascota2 = Mascota("Cosmo", "Gato", 4)

    mascotas = [mascota1, mascota2]

    for mascota in mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
        print("-" * 55)


if __name__ == "__main__":
    main()