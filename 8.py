import statistics

def estadisticas(lista):
    datos = {
        'media': statistics.mean(lista),
        'mediana': statistics.median(lista),
        'moda': statistics.mode(lista),
        'varianza': statistics.variance(lista),
        'desviación típica': statistics.stdev(lista)
    }
    return datos

# Uso de la función
numeros = [1, 2, 3, 4, 5]
print(estadisticas(numeros))
