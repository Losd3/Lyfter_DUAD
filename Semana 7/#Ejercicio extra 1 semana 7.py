#Ejercicio extra 1 semana 7



def add_name():
    while True:
        try:
            name = input("Insert Name:\n")
            if not name.replace(" ", "").isalpha():
                raise ValueError("Insert NAME, do not include numbers")
            
            return name
        except ValueError as ex:
            print(f"Invalid value {ex}")


def add_age():
    class InvalidAgeRange(Exception):
        pass
    while True:
        try:
            age = int(input("Age:\n"))
            if age < 100:
                
                return age
            else:
                raise InvalidAgeRange("Invalid age")
        except ValueError:
            print("Invalid value this value must be a number")
        except InvalidAgeRange:
            print("Age must be from 0 to 99")


def main():
    
    name_value = add_name()
    age_value = add_age()
    print(f"Name: {name_value}")
    print(f"Age: {age_value}")
    
main()


