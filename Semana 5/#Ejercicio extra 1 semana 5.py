#Ejercicio extra 1 semana 5 

my_list = [4, 2, 7, 2, 8, 2, 1]
find_num = 2
counter = 0
for repeated in range(len(my_list)):
    if my_list[repeated] == find_num: 
        counter = counter +1 


print("Number 2 appears: ",counter ,"times")