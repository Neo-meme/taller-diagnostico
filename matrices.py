'''
suma de matrices

crea una matriz ingresada por el usuario y luego sumarlas 
mostrar el resultado de dicha suma 
'''
matriz=[]
m2=[]
resultado=[]
print("Ingresaras datos de la primera matriz ")
for i in range(3):
    fila=[]
    for j in range(3):
        datos = int(input(f"Elemento [{i}][{j}]: "))
        fila.append(datos)
    matriz.append(fila)

print("\nIngresaras datos de la segunda matriz ")
for i in range(3):
    fila=[]
    for j in range(3):
        datos = int(input(f"Elemento [{i}][{j}]: "))
        fila.append(datos)
    m2.append(fila)

for i in range(3):
    fila_resultado = []
    for j in range(3):
        suma = matriz[i][j] + m2[i][j]
        fila_resultado.append(suma)
    resultado.append(fila_resultado)

print(matriz)
print("--------------")
print(m2)
print("--------------")
print(resultado)
