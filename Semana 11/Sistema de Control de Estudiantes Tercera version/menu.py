def list_options():
    options = {
        "0": "Exit",
        "1": "Add new Student",
        "2": "Students information",
        "3": "Top 3 Students",
        "4": "Students score media",
        "5": "Export Data CSV",
        "6": "Import CSV Data",
        "7": "Delete Student",
    }
    return options


def create_panel_menu(opt):
    print("\n*** Students Data Integration System ***\n")

    for option, val in opt.items():
        print(f"{option}. {val}")


def get_user_option(opt):
    while True:
        user_answer = input("Select an option: ").strip()
        if user_answer in opt:
            return user_answer
        print("Invalid option. Try again.")
