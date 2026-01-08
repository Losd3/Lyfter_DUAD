#Ejercicio 2 semana 5 


letters_count = 0
index_reverse = 0


string_input= input("Insert the string you would like to iterate: ")

for cn in range(len(string_input)):
    letters_count = letters_count + 1
    print(string_input[-letters_count])

