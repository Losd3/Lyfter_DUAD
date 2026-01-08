#Ejercicio CSV 2 semana 8 



from csv import DictWriter 
from csv import DictReader




copy_file_path = r"C:\Users\Usuario\Documents\Python\Python Lyfter\Semana 8\Docs\gaming.csv"
new_csv_path  = r"C:\Users\Usuario\Documents\Python\Python Lyfter\Semana 8\Docs\games_result.csv"



def create_spaces(path,second_path):
    headers = (
            "name",
            "gen",
            "developer",
            "classification ESRB"
            ) 
    
    with open(path, "r", encoding="utf-8") as doc:
        with open(second_path,"w",encoding="utf-8")as tab_csv:
            writer = DictWriter(tab_csv,headers, delimiter="\t")
            reader = DictReader(doc)
            writer.writeheader()
            
            new_values = {}
            
            for lines in reader:
                new_values["name"] = lines["name"]
                new_values["gen"] = lines["gen"]
                new_values["developer"] = lines["developer"]
                new_values["classification ESRB"] = lines["classification ESRB"]
                writer.writerow(new_values)

def main():
    create_spaces(copy_file_path,new_csv_path)

main()