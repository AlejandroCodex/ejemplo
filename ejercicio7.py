# 5. Suma de lista
# 👉 Dada una lista de números, calcula la suma sin usar sum().
# Ejemplo:

# Entrada: [3, 5, 7, 9]
# Salida: 24

lista = [3, 5, 7, 9]
sumaTotal = 0

for i in range(len(lista)):
    sumaTotal += lista[i]

print("Entrada:",lista)
print(f"Salida: {sumaTotal}")