import os,msvcrt,time
estudiantes = []

menu = """--- MENÚ ---
1. Agregar estudiante.
2. Buscar estudiante.
3. Eliminar estudiante.
4. Mostrar estudiantes.
5. Salir."""

while True:
    os.system("cls")
    print(menu)
    
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Ingrese nombre del estudiante: ")
        estudiantes.append(nombre)
        print("Estudiante agregado.")
        time.sleep(1.5)
    elif opcion == "2":
        nombre = input("Ingrese estudiante a buscar: ")
        
        if nombre in estudiantes:
            print("Estudiante encontrado.")
        else:
            print("Estudiante no encontrado.")
        time.sleep(1.5)
    elif opcion == "3":
        nombre = input("Ingrese estudiante a eliminar: ")
        
        if nombre in estudiantes:
            estudiantes.remove(nombre)
            print("Estudiante eliminado.")
        else:
            print("Estudiante no existe.")
        time.sleep(1.5)
    elif opcion == "4":
        if len(estudiantes) == 0:
            print("No hay estudiantes registrados.")
        else:
            print("\nLista de estudiantes:")
            for estudiante in estudiantes:
                print(estudiante)
        time.sleep(2.5)
    elif opcion == "5":
        print("Programa finalizado.")
        break
else:
    print("Opción inválida.")