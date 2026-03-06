'''
verificacion de contraseña
minimo 8 carracteres 
mostrar si ingreso 
pedir si es contraseña correcta o incorrecta 
'''

pwd=["password1"]
intentos=0
acceso = False

while intentos <3:
    password =input("Introduce la contraseña: ")

    if len(password) < 8:
        print("Mínimo 8 caracteres")
        intentos += 1
        continue

    if password in pwd:
        acceso = True
        break
    else:
        print("Contraseña incorrecta ")
        intentos +=1

if acceso:
    print("Acceso concedido")
else:
    print("Acceso denegado")
    

