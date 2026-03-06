'''
calcular pares e impares 
separar pares e impares en listas diferentes 
'''
numeros =[]
pares=[]
impar=[]

for i in range(1,15+1):
    n=int(input(f"ingrese el numero {i} : "))
    numeros.append(n)

for j in numeros:
    if j%2==0:
        pares.append(j)
    else:
        impar.append(j)

print("-------------")
print(numeros)
print("-------------")
print(pares)
print("-------------")
print(impar)