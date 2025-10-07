# Tabla de multiplicar
# 👉 Pide un número y muestra su tabla de multiplicar del 1 al 10.
# Ejemplo:

# Entrada: 5
# Salida:
# 5 x 1 = 5
# 5 x 2 = 10
# ...
# 5 x 10 = 50

numero = int(input("Entrada: "))
for i in range(11):
    if(i != 0):
        print(f"{numero} x {i} = {numero * i}")