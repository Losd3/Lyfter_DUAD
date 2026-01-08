#Ejercicio 1 semana 6 

def create_dictionaries():
    animal = [{
        "type": "dog",
        "name": "Loky",
        "age": 2,
        "color": "black",
        "breed": "dachshund"},
    {
        "type": "cat",
        "name": "moon",
        "age": 4,
        "color": "white",
        "breed": "persa"},
    {
        "type": "dog",
        "name": "bruno",
        "age": 1,
        "color": "black",
        "breed": "husky"}]
    
    

    owner = [{
        "name":"david",
        "last_name": "diaz",
        "id": 1234
        
    },
    {
        "name":"hazel",
        "last_name": "jimenez",
        "id": 3214
        
    },
    {
        "name":"francisco",
        "last_name": "segura",
        "id": 9874
        
    }]
    
    
    return animal,owner

def show_information(animal,owner):
    for i in range(len(animal)):
        print("User info:")
        print("Name: ", owner[i]["name"])
        print("Last Name: ", owner[i]["last_name"])
        print("ID: ", owner[i]["id"])
        

        print("Animal info:")
        print("Type: ", animal[i]["type"])
        print("Breed: ", animal[i]["breed"])
        print("Name: ", animal[i]["name"])
        print("***********************************************************")

def main():
    user_data,pet_data  = create_dictionaries ()
    show_information(user_data,pet_data)
    

main()





