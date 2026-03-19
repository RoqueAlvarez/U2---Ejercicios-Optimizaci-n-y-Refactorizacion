# Ejercicio 1
numeros = [1, 2, 3, 4, 5]
total = 0
for i in range(len(numeros)):
    total = total + numeros[i]
print(total)
# ¿Que hace el codigo? Suma los valores de la lista iterando por bumeracion y luego muestra el resultado final
# ¿Que problemas de estilo tiene? Usa range(len(numeros))que creo que es un estilo viejo
#¿Como podria mejorarse? Usando la función sum()
numeros = [1, 2, 3, 4, 5]
total = sum(numeros)
print(total)


# Ejercicio 2
lista = [10, 20, 30, 40]
for i in range(len(lista)):
    print(lista[i])
# Requisitos hacerlo mas pythonico y mejorar legibilidad
lista = [10, 20, 30, 40]
for numero in lista:
    print(numero)


# Ejercicio 3
pares = []
for i in range(1, 101):
    if i % 2 == 0:
        pares.append(i)
# reducir líneas y usar características del lenguaje 
pares = [i for i in range(1, 101) if i % 2 == 0]


# Ejercicio 4
for i in lista:
    for j in lista:
        print(i, j)
#¿Cual es su complejidad? lee toda la lista desde 0 por cada elemento que hay
#¿Por qué puede ser problemático?  se queda pensando la computadora porque el crecimiento se multiplica por cada incremento de elementos que tenga la lista
#¿Como podría evitarse en algunos casos? evitar bucles anidados innecesarios y es mejor usar diccionarios para ser mas directo



# Ejercicio 5
numeros_lista = [5, 10, 15, 20, 25]
# Requisitos 
# codigo limpio
# funciones reutilizables
# evitar duplicacion

# Calcular promedio
def calcular_promedio(nums):
    if not nums:
        return 0
    return sum(nums) / len(nums)

# Encontrar máximo
def encontrar_maximo(nums):
    if not nums:
        return None
    return max(nums)

# Encontrar mínimo
def encontrar_minimo(nums):
    if not nums:
        return None
    return min(nums)