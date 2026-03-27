estudiantes = []

print("-------------Menu--------------")
print("1.Agregar estudiante")
print("2.Buscar estudiante")
print("3.Eliminar estudiantes")
print("4.Mostrar todos los estudiantes")
print("5.Salir")
print("-"*30)
opcion = input("Digite la opcion que deseas: ")


for nombre in range(3):
        nombre = input("Digite los nombres de los estudiantes: ")
        estudiantes.append(nombre)
        print(estudiantes)

nombreVerificar = input("Digite el nombre del estudiantes para verificar que este en la lista: ")
if nombreVerificar in estudiantes:
    print(f"El estudiante {nombreVerificar} esta en la lista")
else:
    print(f"El estudiante {nombreVerificar} no esta en la lista")


nombre_eliminado = (input("Digite el nombre del estudiante que desea eliminar: "))
estudiantes.remove(nombre_eliminado)
print(estudiantes)
print(f"El estudiante {nombre_eliminado} ha sido eliminado")

print(f"Estudiantes en la base de datos: {estudiantes}")

print("Saliendo del sistema...")



