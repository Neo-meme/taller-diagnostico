'''
genera un menu similar a una calculadora

'''
def mostrar_menu():
    print("\n--- CALCULADORA ---")
    print("\n1. SUMAR ")
    print("2. RESTAR")
    print("3. MULTIPLICAR ")
    print("4. DIVIDIR ")
    print("5. SALIR ")

while True:
    mostrar_menu()
    opcion = input("\nSeleccione una opción:")

    if opcion == "1":   
        print("\n")
        n1=int(input("ingresa un numero: "))
        n2=int(input("ingresa otro numero: "))
        sum=n1+n2
        print(f"\nEl resultado es {sum}")
    elif opcion == "2":
        print("\n")
        n1=int(input("ingresa un numero: "))
        n2=int(input("ingresa otro numero: "))
        sum=n1-n2
        print(f"\nEl resultado es {sum}")
    elif opcion == "3":
       print("\n")
       n1=int(input("ingresa un numero: "))
       n2=int(input("ingresa otro numero: "))
       sum=n1*n2
       print(f"\nEl resultado es {sum}")
    elif opcion == "4":
       print("\n")
       n1=int(input("ingresa un numero: "))
       n2=int(input("ingresa otro numero: "))
       if n2 !=0:
           sum=n1/n2
           print(f"\nEl resultado es {sum}")
       else:
           print("no se puede divir por 0")
           
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida. Intente de nuevo.")

       