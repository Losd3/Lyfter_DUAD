#Ejercicio 1 Semana 8 





absolute_path = r"C:\Users\Usuario\Documents\Python\Python Lyfter\Semana 8\Docs\canciones.txt"
absolute_path_new_file = r"C:\Users\Usuario\Documents\Python\Python Lyfter\Semana 8\Docs\new_file.txt"

def open_file_songs(path):
    sorted_list = []
    with open(path, "r",encoding='utf-8') as doc:
        for i in doc:
            sorted_list.append(i.strip())
        sorted_list.sort()
        return sorted_list


def create_sorted_file(sorted_list, path):
    with open (path, "w",encoding='utf-8') as new_file:
        for i in sorted_list:
            new_file.write(i + "\n")
            print(i)






def main():

    
    list_result = open_file_songs(absolute_path)
    create_sorted_file(list_result, absolute_path_new_file)


main()