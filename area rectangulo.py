"""
Programa para calcular el área de un rectángulo.
Solicita al usuario el ancho y el alto, calcula el área
y muestra el resultado en pantalla.
"""

# Función para calcular el área del rectángulo
def calcular_area_rectangulo(ancho, alto):
    area = ancho * alto
    return area


# Mensaje de bienvenida (string)
mensaje_bienvenida = "Bienvenido al programa de cálculo de área"
print(mensaje_bienvenida)

# Entrada de datos (float)
ancho = float(input("Ingrese el ancho del rectángulo: "))
alto = float(input("Ingrese el alto del rectángulo: "))

# Cálculo del área
area_rectangulo = calcular_area_rectangulo(ancho, alto)

# Uso de boolean
area_valida = area_rectangulo > 0

# Salida de datos
print("El área del rectángulo es:", area_rectangulo)

if area_valida:
    print("El área calculada es válida.")
else:
    print("El área calculada no es válida.")
