#Ejercicio Extra JSON #2 Semana 8 

import json

file_path = "poklist.json"


def read_json_file(doc):

    with open(doc,"r",encoding="utf-8") as doc_json:
        data_reader = json.load(doc_json)
        
        return data_reader

def write_user_input():
    while True:

        answer = input("Insert the Pokemon type you are looking for: \n")
        if answer.isalpha():
            return answer
            
        else:
            print("This value must be a string")

def write_format(ans,data):

    found = False
    print(f"List of Pokemons with this type: {ans.title()} ")
    ans = ans.lower()
    print("=" * 20)
    
    for pokemon in data:
        if ans.title() in pokemon["type"]:
            
            print(pokemon["name"]["english"])
            found = True
    if not found:
        print(f"Type '{ans.title()}' was not found")


def main():
    
    data = read_json_file(file_path)
    user_ans = write_user_input()
    write_format(user_ans,data)

main()