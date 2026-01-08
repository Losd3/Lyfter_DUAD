#Ejercicio 4 semana 4 
# Cree un programa que le pida tres números al usuario y muestre el mayor. 

num1 = int(input("Insert first number "))
num2 = int(input("Insert second number "))
num3 = int(input("Insert third number "))

if num1 > num2 and num1 > num3:
    print(num1,"Is the highest number!")
else:
    if num2 > num1 and num2 > num3:
        print(num2,"Is the highest number!")
    else:
        if num1 == num2 and num2 == num3:
            print("Al numbers are the same")
        else:
            print(num3,"Is the highest number!")