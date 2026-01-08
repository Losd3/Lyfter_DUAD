#Ejercicio extra 3 semana 7


my_list = ['10', 'manzana', '5.5', '3', 'n/a']


def float_converter(my_list):
    sum_total = 0
    for i in my_list:
        try:
            float_value = float(i)
            sum_total += float_value 
            print(f"{i} Sum process succesful! ")
        except ValueError:
            print(f"Invalid value: {i}")
    return sum_total

def main():
    total = float_converter(my_list)
    print(f"Total Sum is: {total}")

main()