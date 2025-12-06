def agregar_estudiante(estudiantes):
    nombre = input("Nombre: ").strip()
    edad = input("Edad: ").strip()
    promedio = input("Promedio: ").strip()

    try:
        edad = int(edad)
        promedio = float(promedio)
    except ValueError:
        print("Error: edad debe ser entero y promedio un número real.")
        return

    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "promedio": promedio
    }

    estudiantes.append(estudiante)
    print("Estudiante agregado con éxito.\n")

def mostrar_estudiantes(estudiantes):
    if not estudiantes:
        print("No hay estudiantes registrados.\n")
        return

    print("\n--- Lista de estudiantes ---")
    for est in estudiantes:
        print(f"Nombre: {est['nombre']}, Edad: {est['edad']}, Promedio: {est['promedio']}")
    print()

def mejor_promedio(estudiantes):
    if not estudiantes:
        print("No hay estudiantes para evaluar.\n")
        return

    mejor = max(estudiantes, key=lambda e: e['promedio'])
    print("\nEstudiante con mejor promedio:")
    print(f"Nombre: {mejor['nombre']}, Edad: {mejor['edad']}, Promedio: {mejor['promedio']}\n")

def buscar_por_nombre(estudiantes):
    nombre = input("Ingrese nombre a buscar: ").strip()

    encontrados = [e for e in estudiantes if e['nombre'].lower() == nombre.lower()]

    if not encontrados:
        print("No se encontró el estudiante.\n")
        return

    print("\n--- Resultado de búsqueda ---")
    for est in encontrados:
        print(f"Nombre: {est['nombre']}, Edad: {est['edad']}, Promedio: {est['promedio']}")
    print()

def eliminar_por_nombre(estudiantes):
    nombre = input("Ingrese nombre a eliminar: ").strip()

    nuevos = [e for e in estudiantes if e['nombre'].lower() != nombre.lower()]

    if len(nuevos) == len(estudiantes):
        print("No se encontró el estudiante.\n")
    else:
        estudiantes[:] = nuevos 
        print("Estudiante eliminado.\n")

def menu():
    estudiantes = []

    while True:
        print("------ Menú -------")
        print("1. Agregar estudiante")
        print("2. Mostrar estudiantes")
        print("3. Mostrar estudiante con mejor promedio")
        print("4. Buscar por nombre")
        print("5. Eliminar por nombre")
        print("6. Salir")

        opcion = input("Opción: ")

        if opcion == "1":
            agregar_estudiante(estudiantes)
        elif opcion == "2":
            mostrar_estudiantes(estudiantes)
        elif opcion == "3":
            mejor_promedio(estudiantes)
        elif opcion == "4":
            buscar_por_nombre(estudiantes)
        elif opcion == "5":
            eliminar_por_nombre(estudiantes)
        elif opcion == "6":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida.\n")

menu()
