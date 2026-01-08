#Ejercicio extra 2 semana 7 



my_list = ['4', 'hola', '10', '5.2']

def list_converter():
    print("Results")
    for i in my_list:
        try:
            i = int(i)
            print(f"{i} converted to integer = {i}")
        except ValueError:
            print(f"Unable to convert {i} to integer")

list_converter()