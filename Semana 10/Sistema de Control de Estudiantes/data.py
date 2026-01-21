#data export and import administration
import actions
import csv
import json
import time 

json_file = "students.json"

def export_students_to_csv():

    with open(json_file,"r",encoding="utf-8") as json_doc:
        data = json.load(json_doc)
    
    with open('avg_students.csv',"w",encoding="utf-8",newline="")as csv_doc:
        writer = csv.DictWriter(csv_doc,fieldnames=["full_name","group","subjects","spanish","english","social_studies","science"])
        writer.writeheader()
        writer.writerows(data)

    print("\nCSV file created successfully!")


def import_data_from_csv():

    users_line_list = []

    while True:
        doc_name = input("Insert Document Name (CSV): \n")
        try:
            with open(doc_name,"r",encoding="utf-8")as csv_doc:
                csv_reader = csv.DictReader(csv_doc)

                for lines in csv_reader:
                    student = {
                        "full_name": lines["full_name"],
                        "group" : lines["group"],
                        "subjects": {
                            "spanish": int(lines["spanish"]),
                            "english": int(lines["english"]),
                            "social_studies": int(lines["social_studies"]),
                            "science": int(lines["science"])
                        }
                    }
                    users_line_list.append(student)
            break
        except FileNotFoundError:
            print(f"{doc_name} was not found!")

    with open("students.json","r",encoding="utf-8")as json_doc:

        students_data = json.load(json_doc)
        students_data.extend(users_line_list)
    
    students_data = actions.remove_duplicates(students_data)

    with open("students.json","w",encoding="utf-8")as new_json:
        json.dump(students_data,new_json,indent=2,ensure_ascii=False)

        print("\n____New data was added successfully!____")

        return doc_name


def create_import_history(doc):

    log_structure = {
        "file": doc,
        "timestamp": time.ctime()

    }
    
    try: 
        with open("history.log","r",encoding="utf-8") as log:
            log_data = json.load(log)
            print(f"\nThe last file imported was {log_data[-1]['file']} on {log_data[-1]['timestamp']}")
            if not isinstance(log_data, list):
                log_data = []
            
    except (FileNotFoundError,json.JSONDecodeError): 
        log_data = []

    log_data.append(log_structure) 

    with open("history.log","w",encoding="utf-8") as log:
            json.dump(log_data,log,indent=2,ensure_ascii=False)
    




