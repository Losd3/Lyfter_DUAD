#Ejercicio Extra CSV #2 Semana 8

from csv import DictReader


file_path = "game_list.csv"

class InvalidOption(Exception):
    pass


def create_menu():
    while True:
        try: 
            user_option = int(input("Select the classification:\n1) Classification: E\n2) Classification: T\n3) Classification: M\n4) Classification: A\n5) Classification: RP\n\nOption: "))
            if user_option > 0 and user_option < 6:
                return user_option
            else:
                raise InvalidOption
        except ValueError:
            print("Answer must be a number!")
        except InvalidOption:
            print("This option is not in the menu")


def access_csv(path,option):
    try:
        with open(path,"r", encoding="utf-8") as csv_file:
            reader = DictReader(csv_file)
            
            for values in reader:

                if option == 1:
                    if values["classification ESRB"] == "E":
                        print(values)

                elif option == 2:
                    if values["classification ESRB"] == "T":
                        print(values)

                elif option == 3:
                    if values["classification ESRB"] == "M":
                        print(values)
                
                elif option == 4:
                    if values["classification ESRB"] == "A":
                        print(values)
                
                elif option == 5:
                    if values["classification ESRB"] == "RP":
                        print(values)
    except FileNotFoundError:
        print(f"This file: {path} is not present ")








def main():
    response = create_menu()
    access_csv(file_path,response)

main()