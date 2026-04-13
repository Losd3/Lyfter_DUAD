import actions
import csv

from student import Student


def export_students_to_csv(students_data):
    fieldnames = [
        "full_name",
        "group",
        "spanish",
        "english",
        "social_studies",
        "science",
    ]

    with open("avg_students.csv", "w", encoding="utf-8", newline="") as csv_doc:
        writer = csv.DictWriter(csv_doc, fieldnames=fieldnames)
        writer.writeheader()
        for student in students_data:
            writer.writerow(student.to_dict())

    print("\nCSV file created successfully!")


def import_data_from_csv(students_data, imported_files, last_imported):
    users_line_list = []

    while True:
        doc_name = input("Insert Document Name (CSV): \n")
        if doc_name in imported_files:
            print(f"{doc_name} was already imported.")
            return
        try:
            with open(doc_name, "r", encoding="utf-8") as csv_doc:
                csv_reader = csv.DictReader(csv_doc)

                for lines in csv_reader:
                    student = Student.from_dict(lines)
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
