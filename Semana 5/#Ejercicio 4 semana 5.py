#Ejercicio 4 semana 5 
my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
imp_test = 0
even_numbers = []

for i in (my_list):
    imp_test = i % 2
    if imp_test == 0:
        even_numbers.append(i)

print(even_numbers)
