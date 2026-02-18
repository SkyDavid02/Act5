def fibonacci(limite):
    serie = []
    a, b = 0, 1
    
    while a <= limite:
        serie.append(a)
        a, b = b, a + b
    
    return serie

# Uso de la función
numero = int(input("Calcular Fibonacci hasta: "))
print("Serie Fibonacci:", fibonacci(numero))
