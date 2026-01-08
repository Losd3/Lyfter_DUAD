#Ejercicio 4 semana 6 

def write_string():
    words = input("Insert your string here: ")
    return words

def rev(words):
    new_words = "" 
    negative_counter = -1 
    for i in range(len(words)):
        new_words = new_words + words[negative_counter] 
        negative_counter = negative_counter -1 
    print(new_words)
        
    


def main():
    words = write_string()
    rev(words)

main()
