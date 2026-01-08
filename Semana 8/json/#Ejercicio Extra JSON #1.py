#Ejercicio Extra JSON #1 

import json
file_json = "poklist.json"


def json_reader(doc):

    with open(doc, "r",encoding="utf-8")as doc_json:

        data = json.load(doc_json)
        
        return data
    

def output_format(data):
    keys_list = data[0].keys()
    for pokemons in data:
        print("="* 20)
        print("***  Pokemon info  ***")
        print("Name: ", pokemons["name"]["english"])
        print(f"Type: {', '.join(pokemons['type'])}")
        print("-"* 20)
        print("Base stats:")
        for stat,value in pokemons["base"].items():
            print(f"{stat}: {value}")
        print("*"* 20)


def main():
    file_json_reader = json_reader(file_json)
    output_format(file_json_reader)

main()