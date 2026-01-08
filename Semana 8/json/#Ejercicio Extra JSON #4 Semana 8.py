#Ejercicio Extra JSON #4 Semana 8 

import json

file_path = "list_poke.json"

def read_json_file(doc):

    with open(doc,"r",encoding="utf-8") as doc:
        data_reader = json.load(doc)
        
        return data_reader
    
    
def average_level_type(info):

    type_stats= {}

    for pokemon in info: 
        level= pokemon["level"]

        for t in pokemon["type"]:
            if t not in type_stats:
                type_stats[t] = {
                    "sum": level,
                    "count": 1
                }
            else: 
                type_stats[t]["sum"] += level
                type_stats[t]["count"] += 1 
    for key, val in type_stats.items():
        avg = val["sum"] / val["count"]
        print(f"Type: {key} -> Level average: {avg:.2f}")


def main():
    json_value = read_json_file(file_path)
    average_level_type(json_value)
    

main()