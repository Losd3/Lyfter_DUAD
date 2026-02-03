

import actions
import csv
import json
import time 


def export_students_to_csv(students_data):
    fieldnames = [
        "full_name",
        "group",
        "spanish",
        "english",
        "social_studies",
        "science",
    ]

    with open('avg_students.csv',"w",encoding="utf-8",newline="")as csv_doc:
        writer = csv.DictWriter(csv_doc, fieldnames=fieldnames)
        writer.writeheader()
        for student in students_data:
            subjects = student.get("subjects", {})
            writer.writerow({
                "full_name": student.get("full_name", ""),
                "group": student.get("group", ""),
                "spanish": subjects.get("spanish", ""),
                "english": subjects.get("english", ""),
                "social_studies": subjects.get("social_studies", ""),
                "science": subjects.get("science", ""),
            })

    print("\nCSV file created successfully!")


def import_data_from_csv(students_data, imported_files, last_imported):

    users_line_list = []

    while True:
        doc_name = input("Insert Document Name (CSV): \n")
        if doc_name in imported_files:
            print(f"{doc_name} was already imported.")
            return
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
            imported_files.add(doc_name)
            last_imported["name"] = doc_name
            break
        except FileNotFoundError:
            print(f"{doc_name} was not found!")

    students_data.extend(users_line_list)
    unique_students = actions.remove_duplicates(students_data)
    students_data.clear()
    students_data.extend(unique_students)
    print("\n____New data was added successfully!____")
    print(f"Last imported file: {last_imported['name']}")


