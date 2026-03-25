# Crear lista
estudiantes = []

# Agregar estudiantes
for i in range(3):
    nombre = input("Ingrese el nombre del estudiante: ")
    estudiantes.append(nombre)

# Mostrar estudiantes
print("\nLista de estudiantes:")
for nombre in estudiantes:
    print(nombre)

# Buscar un estudiante
buscar = input("\nIngrese un nombre para buscar: ")
if buscar in estudiantes:
    print("Sí está en la lista.")
else:
    print("No está en la lista.")