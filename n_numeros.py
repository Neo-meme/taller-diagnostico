'''
numero mayor y menor para n_numeros

'''
cantidad=int(input("Ingrese la cantidad de numeros: "))

for i in range(cantidad):
    n=int(input(f"ingrese numero {i+1} :"))
    
    if i==0:
        mayor=n
        menor=n   
    else:
        if n > mayor:
            mayor=n
        elif n < menor:
            menor=n
       
print(f"el numero menor es {menor}")  
print(f"el numero mayor es {mayor}")