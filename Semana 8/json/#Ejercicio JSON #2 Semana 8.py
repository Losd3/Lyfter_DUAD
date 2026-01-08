#Ejercicio JSON #2 Semana 8 




import json 

file_path = r"C:\Users\Usuario\Documents\Python\Python Lyfter\Semana 8\json\pokemons.json" 

def read_json_file(path):

    try:

        with open(path,"r",encoding="utf-8") as doc:
            data = json.load(doc)
            return data
    except json.decoder.JSONDecodeError:
        print("Empty File ")
        return []
    except FileNotFoundError:
        print("File not found")
        return []
    

def create_new_pokemon():
    
    new_pokemon = {}
    new_pokemon["name"] = {}
    new_pokemon["name"]["english"] = input("Name: ")
    
        
    new_pokemon["type"] = []
    pokemon_type = input("Enter Types separated by a ',': ")
    new_pokemon["type"].append(pokemon_type.strip())
            
    new_pokemon["base"] = {}
    new_pokemon["base"]["HP"] = validate_int_input_pokemon_stats("HP: ")        
    new_pokemon["base"]["Attack"] = validate_int_input_pokemon_stats("Attack: ")
    new_pokemon["base"]["Defense"] = validate_int_input_pokemon_stats("Defense: ")
    new_pokemon["base"]["Sp.Attack"] = validate_int_input_pokemon_stats("Sp.Attack: ")
    new_pokemon["base"]["Sp.Defense"] = validate_int_input_pokemon_stats("Sp.Defense: ")
    new_pokemon["base"]["Speed"] = validate_int_input_pokemon_stats("Speed: ")

    return new_pokemon
        
        
def validate_int_input_pokemon_stats(ans):
    while True:
        try:
            current_ans = int(input(ans))
            return current_ans
        except ValueError:
            print("This values must be a number!")

def write_json(path):

    data = read_json_file(path)
    data.append(create_new_pokemon())

    with open(path,"w",encoding="utf-8") as new:
        json.dump(data,new,indent=4)
    

def main():
    
    write_json(file_path)


main()



