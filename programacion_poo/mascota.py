# programacion_poo/mascota.py
# Definición de la clase Mascota con atributos y métodos solicitados.


class Mascota:
    """Representa una mascota con sus datos básicos y comportamientos."""

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra en consola los datos de la mascota."""
        print(f"Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años")

    def hacer_sonido(self):
        """Devuelve un sonido característico según la especie."""
        especie_normalizada = self.especie.strip().lower()

        if especie_normalizada in ("perro", "canino"):
            sonido = "¡Guau, guau!"
        elif especie_normalizada in ("gato", "felino"):
            sonido = "¡Miau!"
        elif especie_normalizada in ("ave", "pájaro", "loro"):
            sonido = "¡Pío, pío!"
        else:
            sonido = "Sonido característico no registrado."

        print(f"{self.nombre} ({self.especie}) dice: {sonido}")
        return sonido