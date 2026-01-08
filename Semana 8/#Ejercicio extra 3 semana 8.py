#Ejercicio extra 3 Semana *





book_path = r"C:\Users\Usuario\Documents\Python\Python Lyfter\Semana 8\Docs\babilonia.txt"
second_book_path = r"C:\Users\Usuario\Documents\Python\Python Lyfter\Semana 8\Docs\babiloniaUP.txt"

def convert_upper_case_words(path,s_path):
    with open(path,"r",encoding="utf-8") as doc: 
        with open(s_path, "w", encoding="utf-8") as new_book:
        
            for line in doc:
                
                new_book.write(line.upper())
                


def main():
    
    convert_upper_case_words(book_path,second_book_path)

main()
