# Ejercicio 3: Inventario tienda
import os,msvcrt

inventario = {
    "Laptop": 10,
    "Mouse": 25,
    "Teclado": 15
}
while True:
    while True:
        os.system("cls")
        print("Invetario")
        for k in inventario:
            print(k,"->",inventario[k],"unidades")

        producto = input("Ingrese nombre producto: ").strip().title()
        try:
            if not producto == inventario[producto]:
                break
        except:
            print("¡ERROR! Ingrese corectamente el producto.")
            print("---Precione una tecla---")
            msvcrt.getch()
    
    cantidad = int(input("Ingrese cantidad a vender: "))

    if cantidad<=inventario[producto]:
        print("\nVenta realizada")
        inventario[producto] -= cantidad
        print(f"{producto}: {inventario[producto]} unidades")
    else:
        print("No existe stock suficiente!")
        
    print("-------Precione una tecla------")
    msvcrt.getch()
    os.system("cls")