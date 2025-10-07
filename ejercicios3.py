#1. Par o impar
#Escribe un programa que pida un número y diga si es par o impar


numero = int(input("Entrada: "))
if(numero % 2 == 0):
    print("Salida: ",numero, " es par")
else:
    print(f"Salida: {numero} es impar")