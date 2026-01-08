#Ejercicio extra 3 semana 8 


dracula_path = r"C:\Users\Usuario\Documents\Python\Python Lyfter\Semana 8\Docs\dracula.txt"

def count_words(path):
    counter = 0
    with open(path, "r",encoding="utf-8") as doc:
        
        for line in doc:
            
            line = line.lower()
            new_words = line.split()
            counter += len(new_words)
        return counter

def main():

    total_words_count = count_words(dracula_path)
    print(f"This file contains {total_words_count} words")

main()