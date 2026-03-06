'''
calcular cuantas y cuales vocales hay en una frase 
'''
frase = input("Ingresa una frase: ")

caracteres = list(frase.lower())

total_vocal=0
vocal_a=0
vocal_e=0
vocal_i=0
vocal_o=0
vocal_u=0

for i in caracteres:
    if i == "a":
        vocal_a +=1
        total_vocal +=1
    if i == "e":
        vocal_e +=1
        total_vocal +=1
    if i == "i":
        vocal_i +=1
        total_vocal +=1
    if i == "o":
        vocal_o +=1
        total_vocal +=1
    if i == "u":
        vocal_u +=1
        total_vocal +=1

print(f"La frase {frase} tiene {total_vocal} vocales ")
print("--------------")
if vocal_a !=0:
    print(f"La frase {frase} tiene {vocal_a} veces A  ")
if vocal_e !=0:
    print(f"La frase {frase} tiene {vocal_e} veces E  ")
if vocal_i !=0:
    print(f"La frase {frase} tiene {vocal_i} veces I  ")
if vocal_o !=0:
    print(f"La frase {frase} tiene {vocal_o} veces O  ")
if vocal_u !=0:
    print(f"La frase {frase} tiene {vocal_u} veces U  ")

