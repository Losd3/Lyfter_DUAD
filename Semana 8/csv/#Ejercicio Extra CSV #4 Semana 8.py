#Ejercicio Extra CSV #4 Semana 8

from csv import DictReader

file_path =  r"C:\Users\Usuario\Documents\Python\Python Lyfter\Semana 8\Docs\game_list.csv"

class DevNotFound(Exception):
    pass

def user_input():
    user_answer = input("Developer: ").strip().lower()
    

    return user_answer

def create_dev_browser(path,user_dev):
    try:
        with open(path, "r", encoding="utf-8") as doc:
            reader = DictReader(doc)
            print(f"Games Developed by {user_dev.title()}\n")

            found = False
            
            for games in reader:
            
                if games["developer"].lower() == user_dev:                    
                    print(" - Name: ",games["name"]," Genre: ",games["gen"],"Developer: ",games["developer"],"Classification: ",games["classification ESRB"] )
                    found = True
            if not found:
                print("No results found for this Developer")
    except FileNotFoundError:
        print(f"Unable to access {path} file might not be present")

def main():
    user_dev_selection = user_input()
    create_dev_browser(file_path,user_dev_selection)

main()