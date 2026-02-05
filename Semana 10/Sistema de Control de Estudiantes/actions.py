

import json
import csv
import time

class OutRangeValue(Exception):
    pass
path_file = "students.json"
def create_student():
    
    new_student = {}
    new_student["full_name"] = input("Full Name: ")
    new_student["group"] = input("Group: ")
    
    new_student["subjects"] = {}
    new_student["subjects"]["spanish"] = validate_int_input_valid_number("Spanish score: ")
    new_student["subjects"]["english"] = validate_int_input_valid_number("English score: ")
    new_student["subjects"]["social_studies"] = validate_int_input_valid_number("Social studies score: ")
    new_student["subjects"]["science"] = validate_int_input_valid_number("Science score: ")
    try:
        with open(path_file,"r",encoding="utf-8")as doc:
            stu_data = json.load(doc)
            stu_data.append(new_student)
        
        with open(path_file,"w",encoding="utf-8")as doc:
            json.dump(stu_data,doc,indent=2,ensure_ascii=False)
        print(f"\nUser {new_student['full_name']} was added successfully!")
    except (FileNotFoundError, json.JSONDecodeError):
        stu_data = []



def validate_int_input_valid_number(ans):
    while True:
        try:
            current_ans = int(input(ans))
            if current_ans >= 0 and current_ans <= 100: 
                return current_ans
            else:
                raise OutRangeValue
        except OutRangeValue:
            print("Value Should be between 0 and 100")    
        except ValueError:
            print("Value must be a number")


def verify_students_information():

    with open(path_file,"r",encoding="utf-8")as doc:
        data = json.load(doc)
        for students in data:
            print(f"Name: {students['full_name']}")
            print(f"Group: {students['group']}")
            for st, val in students["subjects"].items():
                print(f"{st}: {val}")
            print("-" * 70, "\n" )

        return data

def remove_duplicates(students):
    unique_values = {}

    for stu in students:
        removal_key = (stu["full_name"],stu["group"])
        unique_values[removal_key] = stu

    return list(unique_values.values())


    

def calculate_average_scores():
    with open(path_file,"r",encoding="utf-8")as doc:
        
        data = json.load(doc)
        general_students_average_info = []
        global_sum = 0
        number_students = 0

        for stu in data:
            subjects = stu["subjects"]
            total = sum(subjects.values())
            count = len(subjects)
            media = total / count

            student_details_average = {
            "name" : stu["full_name"],
            "average" : media
                }
            global_sum += media 
            number_students += 1
            general_students_average_info.append(student_details_average)
            
        
        
        with open("avg_students.json", "w", encoding="utf-8") as file_json:
            json.dump(general_students_average_info, file_json, indent=2, ensure_ascii=False)

        average_global = global_sum / number_students
        average_global = round(average_global,2)
        return average_global


def get_total_average():
    print("\n___Global students average___\n")
    print("Average:",calculate_average_scores())


def getting_top_averages():

    calculate_average_scores()
    
    with open("avg_students.json","r",encoding="utf-8")as doc:
        data = json.load(doc)
        sorted_data = sorted(data, key=lambda item: item["average"],reverse=True)
        sorted_data = sorted_data[:3]

        print("\n*** Top 3 students ***")
        for top_students in sorted_data:
            
            print(f"Name: {top_students['name']}: {top_students['average']}")


def delete_user():

    with open(path_file,"r",encoding="utf-8") as doc:

        name = input("Insert Name: ")
        group = input("Insert Group: ")
        

        data = json.load(doc)

        after_removal_students_list = []
        found = False

        for student in data:
            if student["full_name"] == name and student["group"] == group:
                found = True
            else:
                after_removal_students_list.append(student)
        if not found:
            print("\n Student was not found! ")
            return
    removal_answer = input(f"\nWould you like to remove user {name} {group}? Y/N\n")
    removal_answer = removal_answer.lower()

    if removal_answer == "y" or removal_answer == "yes": 
        with open(path_file,"w",encoding="utf-8") as new_json:
            json.dump(after_removal_students_list,new_json,indent=2,ensure_ascii=False)
            print(f"\nStudent {name} from group {group} has been removed successfully!")
            
    elif removal_answer == "n" or removal_answer == "no":
        print("Cancelled! ")

    else:
        print("Invalid option. Cancelled.")
