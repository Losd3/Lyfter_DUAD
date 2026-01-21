#Menu 


import actions
import data as dt 



def list_options():
    options = {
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


def action_caller():

    user_answer = int(input("Select and option: "))
    
    if user_answer == 1: 
        actions.create_student()
    
    elif user_answer == 2:
        data = actions.verify_students_information()
        actions.remove_duplicates(data)

    elif user_answer == 3:
        actions.getting_top_averages()
    
    elif user_answer == 4:
        actions.get_total_average()
    
    elif user_answer == 5:
        dt.export_students_to_csv()

    elif user_answer == 6:
        doc = dt.import_data_from_csv()
        dt.create_import_history(doc)
    
    elif user_answer == 7:
        actions.delete_user()


def main ():
    user_option = list_options()
    create_panel_menu(user_option)
    action_caller()

if __name__ == "__main__":
    main()

