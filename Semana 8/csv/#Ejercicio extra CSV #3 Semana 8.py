#Ejercicio extra CSV #3 Semana 8

from csv import DictReader
file_path = r"C:\Users\Usuario\Documents\Python\Python Lyfter\Semana 8\Docs\game_list.csv"



def open_csv_file(path):

    gen_results = {}
    try:
        with open(path,"r", encoding="utf-8") as doc:
            
            reader = DictReader(doc)
            for games in reader: 
                
                if games["gen"] not in gen_results:
                    gen_results[games["gen"]] = 1
                else:
                    gen_results[games["gen"]] += 1
            return gen_results
    except FileNotFoundError:
        print(f"File: {path} is not present")

def create_output_format(results):

    print("*** Video game genre ***")
    for i,val in results.items():
        print(f"Game genre: {i} \nNumber of games available: {val}")
        print("\n")


def main():
    gen_results = open_csv_file(file_path)
    create_output_format(gen_results)

main()





