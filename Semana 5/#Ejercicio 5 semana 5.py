#Ejercicio 4 semana 5 

all_nums = []

counter = 0
current_num = 0


while counter < 10:
    user_num = int(input("Num:  "))
    all_nums.append(user_num)
    counter = counter + 1 


big_num = all_nums[0]
for n in range(len(all_nums)):
    if all_nums[n] > big_num:
        big_num = all_nums[n]
    
print(all_nums)
print(big_num)