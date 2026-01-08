#Ejercicio JSON #1 Semana 8 




import json 

file_path = r"C:\Users\Usuario\Documents\Python\Python Lyfter\Semana 8\json\text.json"


def read_json_file(path):

    with open(path,"r",encoding="utf-8") as doc:
        data = json.load(doc)

        for i in data:
            print(i)

read_json_file(file_path)