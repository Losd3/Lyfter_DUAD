
import json

class OutRangeValue(Exception):
    pass


def list_students():
    
    students = [ {
    "full_name": "Juan Carlos Pérez",
    "group": "7A",
    "subjects": {
        "spanish": 85,
        "english": 90,
        "social_studies": 78,
        "science": 88
    }
    },
    {
    "full_name": "Luis Alberto Rodríguez",
    "group": "7A",
    "subjects": {
        "spanish": 76,
        "english": 80,
        "social_studies": 74,
        "science": 79
    }       
    },
    {
    "full_name": "Ana Sofía Morales",
    "group": "7C",
    "subjects": {
        "spanish": 88,
        "english": 91,
        "social_studies": 85,
        "science": 90
    }
    },
    {
    "full_name": "Carlos Lopez",
    "group": "8A",
    "subjects": {
        "spanish": 95,
        "english": 66,
        "social_studies": 80,
        "science": 82
    }   
    },
    {
    "full_name": "Ana Rodriguez",
    "group": "10A",
    "subjects": {
        "spanish": 77,
        "english": 64,
        "social_studies": 75,
        "science": 86
    }
    }
    ]
    
    return students

def create_student(students):
    
    new_student = {}
    new_student["full_name"] = input("Full Name: ")
    new_student["group"] = input("Group: ")
    
    new_student["subjects"] = {}
    new_student["subjects"]["spanish"] = validate_int_input_valid_number("Spanish score: ")
    new_student["subjects"]["english"] = validate_int_input_valid_number("English score: ")
    new_student["subjects"]["social_studies"] = validate_int_input_valid_number("Social studies score: ")
    new_student["subjects"]["science"] = validate_int_input_valid_number("Science score: ")

    students.append(new_student)

def calculate_average_scores(students):
    general_students_average_info = []
    global_sum = 0
    number_students = 0

    for stu in students:
        subjects = stu["subjects"]
        media = sum(subjects.values()) / len(subjects)

        general_students_average_info.append({
            "name": stu["full_name"],
            "average": round(media, 2)
        })

        global_sum += media

    average_global = round(global_sum / len(students), 2)

    return average_global, general_students_average_info
    
#def get_total_average():
#    print("\n___Global students average___\n")
#    print("Average:",calculate_average_scores())

def getting_top_averages(avg_students):

    top_3 = sorted(
        avg_students,
        key=lambda item: item["average"],
        reverse=True
    )[:3]

    return top_3

def remove_duplicates(students):
    unique_values = {}

    for stu in students:
        removal_key = (stu["full_name"],stu["group"])
        unique_values[removal_key] = stu

    return list(unique_values.values())

    

def get_student_info(students):
    for student in students:
        print("-" * 20 )
        print(f"Name: {student['full_name']}")
        print(f"Group: {student['group']}")
        print(f"Spanish: {student['subjects']['spanish']}")
        print(f"English: {student['subjects']['english']}")
        print(f"Social Studies: {student['subjects']['social_studies']}")
        print(f"Science: {student['subjects']['science']}")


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


def delete_user(students):
    name = input("Insert Name: ")
    group = input("Insert Group: ")

    after_removal_students_list = []
    found = False

    for student in students:
        if student["full_name"] == name and student["group"] == group:
            found = True
        else:
            after_removal_students_list.append(student)

    if not found:
        print("\nStudent was not found!")
        return

    removal_answer = input(f"\nWould you like to remove user {name} {group}? Y/N\n")
    removal_answer = removal_answer.lower()

    if removal_answer in ("y", "yes"):
        students.clear()
        students.extend(after_removal_students_list)
        print(f"\nStudent {name} from group {group} has been removed successfully!")
    elif removal_answer in ("n", "no"):
        print("Cancelled!")
    else:
        print("Invalid option. Cancelled.")




