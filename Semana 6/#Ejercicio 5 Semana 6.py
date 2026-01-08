#Ejercicio 5 Semana 6 

def write_input():
    input_word = input("Insert your string: ")
    sentence = list(input_word)
    return sentence 


def counter_capitals(sentence):
    upper_count = 0
    lower_count = 0
    for i in sentence:
        
        if i.isupper():
            upper_count += 1 
        else:
            if i.islower():
                lower_count += 1
    print(f"There’s {upper_count} upper cases and {lower_count} lower cases")
    


def main():
    input_writer = write_input()
    counter_capitals(input_writer)

main()
