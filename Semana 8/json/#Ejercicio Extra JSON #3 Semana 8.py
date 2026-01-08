#Ejercicio Extra JSON #3 Semana 8 

import json

file_path = "poklist.json"


def read_json_file(doc):

    with open(doc,"r",encoding="utf-8") as doc_json:
        data_reader = json.load(doc_json)
        
        return data_reader
    

def output_format(data):
    
    for pokemons in data:
        print("="* 20)
        print("Name: ", pokemons["name"]["english"])
        for stat,value in pokemons["base"].items():
            print(f"{stat}: {value}")
        


def main():
    file_json_reader = read_json_file(file_path)
    output_format(file_json_reader)

main()