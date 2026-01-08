#Ejercicio 1 CSV Semana 8 

from csv import DictWriter


doc_path = r"C:\Users\Usuario\Documents\Python\Python Lyfter\Semana 8\Docs\games.csv"





def create_range_of_games():
    while True:
            try: 
                games_number = int(input("Number of games: "))
                
                return games_number
            except ValueError:
                print("The value should be a number ")




def write_csv(path,games_number):

    headers = (
        "name",
        "gen",
        "developer",
        "classification ESRB"
    )

    with open(path,"w",newlien="",encoding="utf-8") as doc: 
        writer = DictWriter(doc, headers)
        writer.writeheader()
        
        for h in range(games_number):
            lines_values = {
            "name": "",
            "gen": "",                "developer": "",
            "classification ESRB": ""
            }
            lines_values["name"] = input("Game Name: ")
            lines_values["gen"] = input("Genre: ")
            lines_values["developer"] = input("Developer: ")
            lines_values["classification ESRB"] = input("Classification: ")
            writer.writerow(lines_values)


def main():
    num = create_range_of_games()
    write_csv(doc_path,num)

main()