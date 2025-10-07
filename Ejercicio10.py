# 8. Adivina el número
# 👉 El programa genera un número aleatorio entre 1 y 100, y el usuario debe adivinarlo.
# Ejemplo:

# Número generado: 42
# Entrada usuario: 50 → "Muy alto"
# Entrada usuario: 30 → "Muy bajo"
# Entrada usuario: 42 → "¡Correcto!"

import random

numero_aleatorio = random.randint(1, 100)
numero_usuario = int(input("Entrada Usuario: "))
while(numero_aleatorio != numero_usuario):
    if(numero_usuario > numero_aleatorio):
        print(f"Entrada usuario: {numero_usuario} -> Muy alto")
    else:
        print(f"Entrada usuario: {numero_usuario} -> Muy bajo")
    numero_usuario = int(input("Entrada Usuario: "))
print("¡Correcto!")