

def mostrar_menu():
    print("\n--- MENÚ DE OPCIONES ---")
    print("Acontinuacion encontraras los programas que deseas ejecutar")
    print("\n1. Numero mayor y menor")
    print("2. promedio de notas")
    print("3. Contador de pares e impares ")
    print("4. validador contraseña ")
    print("5. Factorial ")
    print("6. suma de matrices ")
    print("7. busqueda en arreglo ")
    print("8. Menu de operaciones ")
    print("9. fibonacci ")
    print("10. Conteo de vocales ") 
    #profe solo hay hasta el 10 , el miercoles llevo ya los 5 faltantes 
    print("11. ordenamiento ")
    print("12. funcion para numero primo  ")
    print("13. registro de ventas ")
    print("14. convercion de temperatura")
    print("15. Control de inventario  ")       
    print("16. Salir ")

while True:
    mostrar_menu()
    opcion = input("\nSeleccione una opción:")

    if opcion == "1":
        print("\n")
        import n_numeros
    elif opcion == "2":
        print("\n")
        import notas
    elif opcion == "3":
       print("\n")
       import pares
    elif opcion == "4":
       print("\n")
       import password
    elif opcion == "5":
       print("\n")
       import factorial
    elif opcion == "6":
       print("\n")
       import matrices
    elif opcion == "7":
       print("\n")
       import busqueda
    elif opcion == "8":
       print("\n")
       import calculadora
    elif opcion == "9":
       print("\n")
       import fibonacci
    elif opcion == "10":
       print("\n")
       import vocales
    elif opcion == "11":
       print("\n")
       #import pares
    elif opcion == "12":
       print("\n")
       #import pares
    elif opcion == "13":
       print("\n")
       #import pares
    elif opcion == "14":
       print("\n")
       #import pares
    elif opcion == "15":
       print("\n")
       #import pares
    elif opcion == "16":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida. Intente de nuevo.")
