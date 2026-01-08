#Ejercicio extra 3 semana 5 


my_list = [9, 4, 7, 1, 5]

val_min = my_list[0]

for i in range(len(my_list)):
    if my_list[i] < val_min:
        val_min = my_list[i]

print("The Smallest value is: ",val_min)