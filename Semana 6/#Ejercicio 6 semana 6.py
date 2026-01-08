#Ejercicio 6 semana 6 


def create_sorted_list():

    sentence = "python-variable-funcion-computadora-monitor"
    sentence = sentence.split('-')
    sentence.sort()
    
    return sentence


def converter_string(sentence):
    new_sentence = "-".join(sentence)    
    print(new_sentence)

def main():
    original_list = create_sorted_list()
    converter_string(original_list)

main()




