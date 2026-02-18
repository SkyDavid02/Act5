def es_primo(numero):
    if numero <= 1:
        return False
    
    for i in range(2, numero):
        if numero % i == 0:
            return False
    
    return True

# Uso de la función
num = int(input("Ingrese un número: "))

if es_primo(num):
    print(num, "es primo")
else:
    print(num, "no es primo")
