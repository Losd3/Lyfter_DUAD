
import actions
import data


def list_options():
    options = {
        "0" : "Exit",
        "1" : "Add new Student",
        "2" : "Students information",
        "3" : "Top 3 Students",
        "4" : "Students score media",
        "5" : "Export Data CSV",
        "6" : "Import CSV Data",
        "7" : "Delete Student"
}
    return options


def create_panel_menu(opt):

    print("\n*** Students Data Integration System ***\n")
    
    for option,val in opt.items():
        print(f"{option}. {val}")


def action_caller(students_data, imported_files, last_imported):

    

    user_answer = int(input("Select an option: "))

    if user_answer == 0:
        print("Goodbye!")
        return False

    if user_answer == 1:
        actions.create_student(students_data)

    elif user_answer == 2:
        actions.get_student_info(students_data)

    elif user_answer == 3:
        average_global, avg_students = actions.calculate_average_scores(students_data)
        top_3 = actions.getting_top_averages(avg_students)


        print("Top 3 Students:")
        for student in top_3:
            print(f'Name: {student["name"]} -  Average: {student["average"]}')
    
    elif user_answer == 4:
        average_global, avg_students = actions.calculate_average_scores(students_data)
        print(f"\nThe Global Average is: {average_global}")
        
    
    elif user_answer == 5:
        data.export_students_to_csv(students_data)
    

    elif user_answer == 6:
        data.import_data_from_csv(students_data, imported_files, last_imported)
    
    elif user_answer == 7:
        actions.delete_user(students_data)

    return True
        


def main(students_data, imported_files, last_imported):
    user_option = list_options()
    create_panel_menu(user_option)
    return action_caller(students_data, imported_files, last_imported)

if __name__ == "__main__":
    students_data = actions.list_students()
    imported_files = set()
    last_imported = {"name": None}
    main(students_data, imported_files, last_imported)
