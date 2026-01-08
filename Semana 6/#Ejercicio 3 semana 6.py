#Ejercicio 3 semana 6 

def create_list_num():
    list_len = int(input("How many numbers is the list going to have? "))
    numbers = []
    for i in range(list_len):
        current_num = int(input("Insert number: "))
        numbers.append(current_num)
    print(numbers)
    return numbers

def sum_numbers(numbers):
    total = 0
    for i in numbers:
        total = total + i 
    return total 

def main():
    nums = create_list_num()
    total = sum_numbers(nums)
    print("Total is:",total)


main()




