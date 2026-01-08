#Ejercicio1 semana 4 
#1. Experimente haciendo sumas entre distintos tipos de datos y apunte los resultados.
    #1. Si le salen errores, **no se asuste.** Lealos e intente comprender qué significan.
    #*Los errores son oportunidades de aprendizaje.* 


print("This program provides the results when you use different data types.\n")

string_value = input("Insert a string: ")
int_value = int(input("Insert int value: "))


print("\nFor example: string + string → ? ")
strings_result = string_value + string_value
print("This is possible and this is the result of the operation when you add 2 string:\n",strings_result,"\n")

print("Then if you try: int + int: ")
ints_result = int_value + int_value 
print("Sure, this is a valid math operation and the result is:\n",ints_result,"\n")

print("But when you try: string + int → ? The following message comes up:\n")
ints_and_string = "TypeError: unsupported operand type(s) for +: 'int' and 'str'\n >>> This means you can not complete a Math operation using these two data types \n"
print(ints_and_string)

names = ["David,Jose,Luis,Hazel,Maria,Fabiana"]
last_names= ["Diaz,Moreno,Jiminez,Herrera,Fernandez,Porras"]

print("You can also add 2 lists and this is the result: \n")
sum_lists = names + last_names
print(sum_lists)
#print("This is possible and this is the result of the operation when you add 2 string:\n",strings_result,"\n","Sure, this is a valid math operation and the result is:\n",ints_result,"\n","This type of operation will generate the following Error",ints_and_string)
#print("********************************************")


print("\nAdding a string and a list has the following result: \n")
string_and_list = "TypeError: can only concatenate str not 'list' to str\n >>> This error means you can not add a list to a string value this way"
print (string_and_list)

print("\nIt is possible to add a float value and an int value, this is the result:")
float_and_int = 4.15 + int_value
print(float_and_int,"\n")

print("To complete this test example you can add booleans, in this example we are going to do the following:False + False ")
bools_sum = False + False 
print("This is the result of the process: ",bools_sum)
























