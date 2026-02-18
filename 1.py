def area_rectangulo(base, altura):
    return base * altura

# Uso de la función
base = float(input("Ingresa la base: "))
altura = float(input("Ingresa la altura: "))

area = area_rectangulo(base, altura)
print("El área del rectángulo es:", area)
