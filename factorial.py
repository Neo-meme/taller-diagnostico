'''
calcular el factorial de un numero
esta vez como la profe lo dijo 5*4*3*2*1
y no 1*2*3*4*5
'''
num = int(input("Ingresa un número: "))
fac = 1

for i in range(num, 0, -1):
    fac *= i

print(f"El factorial de {num} es: {fac}")
