'''
promedio de notas ingresadas por el usuario 
mostrar promedio 
mostrar cuales notas son mayores o igual al promedio 
'''
notas=[]
prom=0
contador=0

for i in range(1,20+1):
    n=float(input(f"Ingresa la nota del estudiante {i} : "))
    notas.append(n)

    prom=sum(notas)/20

for n in notas:
    if n>= prom:
        contador +=1   

print("--------------------")
print(f"el arreglo es: {notas}")
print(f"el promedio de notas: {prom}")
print(f"Las notas mayores al promedio son : {contador}")
print("--------------------")