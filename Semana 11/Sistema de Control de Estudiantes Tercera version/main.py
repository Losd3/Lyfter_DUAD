import actions
import data
import menu


def options_reader():
    students_data = []
    imported_files = set()
    last_imported = {"name": None}

    while True:
        options = menu.list_options()
        menu.create_panel_menu(options)
        user_answer = menu.get_user_option(options)

        if user_answer == "0":
            print("Goodbye!")
            break
        if user_answer == "1":
            actions.create_student(students_data)
        elif user_answer == "2":
            actions.get_student_info(students_data)
        elif user_answer == "3":
            average_global, avg_students = actions.calculate_average_scores(students_data)
            top_3 = actions.getting_top_averages(avg_students)

            print("Top 3 Students:")
            for student in top_3:
                print(f"Name: {student['name']} -  Average: {student['average']}")
        elif user_answer == "4":
            average_global, _avg_students = actions.calculate_average_scores(students_data)
            print(f"\nThe Global Average is: {average_global}")
        elif user_answer == "5":
            data.export_students_to_csv(students_data)
        elif user_answer == "6":
            data.import_data_from_csv(students_data, imported_files, last_imported)
        elif user_answer == "7":
            actions.delete_user(students_data)


def main():
    options_reader()


if __name__ == "__main__":
    main()
