#Ejercicio extra 4 Semana 8 

import time as tm

doc_path = r"C:\Users\Usuario\Documents\Python\Python Lyfter\Semana 8\Docs\updates.txt"

def write_text(path):

    text = input("Insert your input: ") + " - " 
    timer = tm.ctime(tm.time())
    with open(path,"a",encoding="utf-8") as doc:
        
        doc.write(text + timer) 

def main():

    write_text(doc_path)

main()
