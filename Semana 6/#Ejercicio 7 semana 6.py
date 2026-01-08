#Ejercicio 7 semana 6 


def create_list_num():
    numbers_in_list = int(input("Insert how many numbers you will have in the list: "))
    num_list = []
    for i in range(numbers_in_list):
        numbers = int(input(f"Insert num {i+1}: "))
        num_list.append(numbers)
    return num_list


def calculate_prime_numbers(numlist):
    import math as mt
    prim = []
    no_prim = []
    for i in range(len(numlist)):
        num = numlist[i]
        if num <= 1 : 
            no_prim.append(numlist[i])
        else: 
            is_prime = True
            for n in range(2, int(mt.sqrt(num)) + 1):
                if num % n == 0:
                    is_prime = False
                    break

            if is_prime:
                prim.append(num)
            else:
                no_prim.append(num)

    print("Prime numbers:", prim)
    print("No Prime numbers::", no_prim)

def main():
    all_nums_list = create_list_num()
    calculate_prime_numbers(all_nums_list)

main()