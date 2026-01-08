#Ejercicio extra CSV Semana 8 






from csv import DictReader




file_path = "gaming.csv"

def open_csv(path):
    try:
        with open(path, "r", encoding="utf-8")as csv:
        
            reader = DictReader(csv)
            for lines in reader:
                print("Name: ",lines["name"])
                print("Genre: ",lines["gen"])
                print("Developer: ",lines["developer"])
                print("Classification: ", lines["classification ESRB"],"\n")
    except FileNotFoundError:
            print(f"This file {path} was not found")

open_csv(file_path)