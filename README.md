# Taller Práctico - Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

## Sistema de Gestión de Mascotas

**Estudiante:** Danae Cristina Toabanda Cuasapaz 
**Asignatura:** Programación Orientada a Objetos  
  
## Estructura del Repositorio

```text
gestion-mascotas-poo-py/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

## Descripción de los Programas
- **Programación Tradicional (`programacion_tradicional/tradicional.py`):** Registra y muestra el nombre, especie y edad de mascotas solicitadas por teclado mediante funciones y variables, sin utilizar clases ni objetos.
- **Programación Orientada a Objetos (`programacion_poo/mascota.py` y `programacion_poo/main.py`):** Modela la entidad `Mascota` con los atributos `nombre`, `especie` y `edad`, e implementa los métodos `mostrar_informacion()` y `hacer_sonido()`, instanciando objetos desde `main.py`.

## Reflexión: Programación Tradicional vs. POO
En la programación tradicional, los datos y las funciones quedan separados; esto funciona bien para scripts cortos, pero al crecer el proyecto exige pasar múltiples variables o tuplas entre funciones. En la Programación Orientada a Objetos, los datos y comportamientos se encapsulan dentro de la clase `Mascota`, lo que facilita reutilizar el modelo, dividir responsabilidades en archivos (`mascota.py` y `main.py`) y mantener el código más ordenado.