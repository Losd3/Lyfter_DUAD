#Ejercicio 3 semana 4 
#Cree un programa con un numero secreto del 1 al 10. El programa no debe cerrarse hasta que el usuario adivine el numero. 

import random

nums = [1,2,3,4,5,6,7,8,9,10]

secret_num = random.choice(nums)

user_num = int(input("Insert a number between 1 and 10: "))


while user_num != secret_num:
    user_num = int(input("Wrong Number try again: "))

print("Congrats, the secret number is: ",user_num)
