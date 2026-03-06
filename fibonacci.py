'''
Docstring para fibonacci
'''
def fibonacci(n):
    a, b = 0, 1
    for i in range(n):
        print(a, end=' ')
        a, b = b, a + b  


valor=int(input("ingresa un numero : "))
fibonacci(valor)