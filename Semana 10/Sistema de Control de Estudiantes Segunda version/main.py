from menu import main
import actions

students_data = actions.list_students()
imported_files = set()
last_imported = {"name": None}

while True:
    should_continue = main(students_data, imported_files, last_imported)
    if not should_continue:
        break

