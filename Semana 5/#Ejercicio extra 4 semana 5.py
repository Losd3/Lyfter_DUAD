#Ejercicio extra 4 semana 5


my_list = [10, 20, 30, 40, 50] 
new_list = []
media = 0 
sum_listed_values = 0
num_count = len(my_list)

for i in range(len(my_list)):
    
    sum_listed_values = sum_listed_values + my_list[i]
    
media = int(sum_listed_values / num_count)

for i in range(len(my_list)):
    if my_list[i] > media:
        new_list.append(my_list[i])

    

print("The Media is: ", media)
print("New List: ",new_list)

