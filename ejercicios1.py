#Escribir un programa que pregunte al usuario por el número de horas trabajadas y el coste por hora. 
#Después debe mostrar por pantalla la paga que le corresponde.

# n_horas = float(input("# horas trabajadas: "))
# coste_hora = float(input("coste por hora: "))
# paga = n_horas * coste_hora
# # La paga correspondiente es: "paga" bs.
# print("La paga correspondiente es: " ,paga , "bs.")
# print(f"La paga correspondiente es: {paga} bs.")


#Escribir un programa que pida al usuario su peso (en kg) y estatura (en metros), 
# calcule el índice de masa corporal y lo almacene en una variable, y muestre por 
# pantalla la frase Tu índice de masa corporal es <imc> donde <imc> es el índice 
# de masa corporal calculado redondeado con dos decimales.

# formula de imc : peso / altura^2

# peso = float(input("introduce peso en kg: "))
# altura = float(input("introduce altura en m: "))
# imc = peso / altura ** 2

# print(f"Tu índice de masa corporal es {round(imc,2)}")



# Una panadería vende barras de pan a 3.49 Bs cada una. 
# El pan que no es el día tiene un descuento del 60%. 
# Escribir un programa que comience leyendo el número de barras vendidas que no son del día. 
# Después el programa debe mostrar el precio habitual de una barra de pan, 
# el descuento que se le hace por no ser fresca y el coste final total

# barra de pan 3.49

# nro_barras = int(input("# de barras vedidas que no son del dia: "))
# preciohabitual = 3.49
# descuento = 0.6
# costetotal = nro_barras * preciohabitual * (1 - descuento)

# print(f"precio habitual : {preciohabitual}"+"\n"+f"descuento por no ser fresco: {descuento}"+"\n"+f"coste total: {costetotal}")


# Escribir un programa que pida al usuario un número entero y muestre por pantalla un triángulo rectángulo 
# como el de más abajo, de altura el número introducido.
# * (1)
# ** (2)
# *** (3)
# **** (4)
# ***** (5)

n = int(input("ingrese n: "))
for i in range(n):
    for j in range(i+1):
        print("*", end = "") #end -> define como terminara en cada iteracion, en este caso vacio "" para concatenar los *
    print()