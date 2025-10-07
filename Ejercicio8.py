# 6. Palíndromo
# 👉 Verifica si una palabra es palíndroma.
# Ejemplo:

# Entrada: "reconocer"
# Salida: Es palíndromo

# Entrada: "python"
# Salida: No es palíndromo

palabra = input("Entrada: ")
nueva_palabra = ""
cantidad = len(palabra) - 1
while(cantidad >= 0):
    nueva_palabra += palabra[cantidad]
    cantidad -= 1
# if(palabra == nueva_palabra):
#     print("Es palindromo")
# else:
#     print("No es palindromo")


if(palabra == palabra[::-1]):
    print("Es palindromo")
else:
    print("No es palindromo")