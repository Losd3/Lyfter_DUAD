#Ejercicio diccionarios 2 semana 5 

list_a = ["first_name", "last_name", "role"]
list_b = ["Alek", "Castillo", "Software Engineer"]
engineers  = {}
for i in range(len(list_a)):
    engineers[list_a[i]] = list_b[i]

print(engineers)
