'''
busqueda de numero 
se crea un arreglo o lista de 10 datos 
y dentro de esa lista buscar un numero que el usuario desee 
'''
datos=[]
for i in range(10):
    num=int(input(f"Ingresa el numero {i+1} : "))
    datos.append(num)

opcion=int(input("¿Que numero deseas buscar? ")) 

if opcion in datos:
    print(f"El número {opcion} está en la lista")
    posicion = datos.index(opcion)
    print(f"la posicion del numero {opcion} es la posicion {posicion}")
else:
    print("El número no existe en la lista")


