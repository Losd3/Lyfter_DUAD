##Ejercicio 2 semana 4 

#Cree un programa que le pida al usuario su nombre, apellido, y edad, y muestre si es un bebé, niño, preadolescente, adolescente, adulto joven, adulto, o adulto mayor. 

name = input("Name: ")
last_name = input("Last name: ")
age = int(input("Age: "))

if age <= 3:
    print(name, last_name,"Based on your age you are a baby")
else :
    if age <= 12:
        print(name, last_name,"Based on your age you are a young teenager")
    else: 
        if age <= 17: 
            print(name, last_name,"Based on your age you are a teenager")
        else:
            if age <= 35:
                print(name, last_name,"Based on your age you are an young adult")
            else:
                if age <= 65:
                    print(name, last_name,"Based on your age you are an adult")
                else:
                    print(name, last_name,"Based on your age you are a senior citizen") 