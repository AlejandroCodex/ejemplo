# 4. Número primo
# 👉 Verifica si un número es primo.
# Ejemplo:

# Entrada: 11
# Salida: 11 es primo

# Entrada: 12
# Salida: 12 no es primo

numero = int(input("Entrada: "))
contador = 0
for i in range(1,numero+1):
    if(numero % i == 0):
        contador += 1
if(contador == 2):
    print(f"Salida: {numero} si es primo")
else:
    print(f"Salida: {numero} no es primo")