def dibujar_rectangulo():
    ancho = int(input("Ingrese la anchura: "))
    alto = int(input("Ingrese la altura: "))
    
    for i in range(alto):
        for j in range(ancho):
            print("*", end="")
        print()

# Uso de la función
dibujar_rectangulo()
