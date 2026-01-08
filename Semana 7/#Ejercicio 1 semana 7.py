#Ejercicio 1 semana 7







current_num = 0

def create_menu():
    try:
        print("*************************************")
        print(f"***** Current Number value {current_num} *****")
        print("*************************************")
        option = int(input("Select operation:\n1:Sum\n2:Rest\n3:Multiply\n4:Div\n5:Remove Result\n"))
        if option not in range(1,6):
            raise ValueError(f"Invalid Option {option}")
        return option
        
    except ValueError:
        print("Enter a valid option: ")


def printer_value(current_num):
    
    print(f"The value is {current_num}")
    

def apply_operation(option):
    global current_num

    if option == 1:
        num = int(input("Insert num:\n"))
        current_num += num

    elif option == 2:
        num = int(input("Insert num:\n"))
        current_num -= num

    elif option == 3:
        num = int(input("Insert num:\n"))
        current_num *= num

    elif option == 4:
        try:
            num = int(input("Insert num:\n"))
            current_num /= num
        except ZeroDivisionError:
            print("Unable to divide by zero")
            return

    elif option == 5:
        current_num = 0

    printer_value(current_num)




def main():
    while True:
        menu_option = create_menu()
        apply_operation(menu_option)
        continue_answer = input("Press enter to continue or type 'Exit'\n")
        continue_answer = continue_answer.lower()
        if continue_answer == "exit":
            break

main()