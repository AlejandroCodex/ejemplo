# 3. Contar vocales
# 👉 Pide una cadena y cuenta cuántas vocales tiene.
# Ejemplo:

# Entrada: "Computadora"
# Salida: La palabra tiene 5 vocales

cadena = input("Entrada: ")
vocales = 0
for i in range(len(cadena)):
    if(cadena[i] == 'a' or cadena[i] == 'e' or cadena[i] == 'i' or cadena[i] == 'o' or cadena[i] == 'u'):
        vocales += 1
print(f"La palabra tiene {vocales} vocales")