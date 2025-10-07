
# 7. Fibonacci
# 👉 Genera la secuencia de Fibonacci hasta n términos.
# Ejemplo:

# Entrada: 7
# Salida: 0, 1, 1, 2, 3, 5, 8


n = int(input("Entrada: "))
a = 1
b = -1
for i in range(1,n+1):
    c = a + b
    print(c, end=",")
    b = a
    a = c