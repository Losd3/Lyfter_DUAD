#Ejercicio extra 2 semana 5 

my_list = [3, 6, 0, -2, 4] 

nums_positive = 0
nums_negative = 0
zero = 0 
counter = 0 

user_num = int(input("Insert num: "))

for i in range(len(my_list)):
    if user_num == my_list[i]:
        counter = counter + 1
    if my_list[i] < 0:
        nums_negative = nums_negative +1
    else:
        if my_list[i] == 0:
            zero = zero +1 
        else: 
            nums_positive = nums_positive +1 

print("Your number: ",user_num, "is present: ",counter, " times.")
print("Total negative numbers: ",nums_negative)
print("Total Positive numbers: ",nums_positive)
print("The number zero is present: ",zero, " times")