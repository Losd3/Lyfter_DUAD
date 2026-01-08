#Ejercicio extra 1 Semana 8 





path = r"C:\Users\Usuario\Documents\Python\Python Lyfter\Semana 8\Docs\file1.txt"
secondary_file_path = r"C:\Users\Usuario\Documents\Python\Python Lyfter\Semana 8\Docs\file2.txt"

def create_one_line():
    
    with open(path,"r",encoding='utf-8')as doc:
        with open(secondary_file_path,"w",encoding='utf-8')as txt:
            for words in doc:
                txt.write(words.strip() + " ")
                

create_one_line()