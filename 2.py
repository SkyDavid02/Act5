def separar(lista):
    pares = []
    impares = []
    
    for num in lista:
        if num % 2 == 0:
            pares.append(num)
        else:
            impares.append(num)
    
    return sorted(pares), sorted(impares)

# Uso de la función
numeros = [5, 2, 9, 8, 1, 4, 7, 6]
pares, impares = separar(numeros)

print("Pares:", pares)
print("Impares:", impares)
