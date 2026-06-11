numeros = []

for i in range(5):
    num = int(input(f"Ingrese número {i+1}: "))
    numeros.append(num)
    
suma = sum(numeros)
promedio = suma / len(numeros)

print("Lista:", numeros)
print("Suma:", suma)
print("Promedio:", promedio)