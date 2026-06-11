numeros = []

for i in range(8):
    num = int(input(f"Ingrese número {i+1}: "))
    numeros.append(num)
    
mayor = numeros[0]
menor = numeros[0]

for num in numeros:
    if num > mayor:
        mayor = num

    if num < menor:
        menor = num
        
print("Lista:", numeros)
print("Número mayor:", mayor)
print("Número menor:", menor)
print("Cantidad de elementos:", len(numeros))