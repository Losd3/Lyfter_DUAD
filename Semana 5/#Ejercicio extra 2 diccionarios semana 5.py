#Ejercicio extra 2 diccionarios semana 5 




employees = [
    {"name": "Carlos", "email": "carlos@empresa.com", "department": "Ventas"},
    {"name": "Ana", "email": "ana@empresa.com", "department": "TI"},
    {"name": "Luis", "email": "luis@empresa.com", "department": "Ventas"},
    {"name": "Sofía", "email": "sofia@empresa.com", "department": "RRHH"},
]

list_deparments = {
    
}

for i in range(len(employees)):
    if employees[i]["department"] in list_deparments:
        list_deparments[employees[i]["department"]].append(employees[i])
    else:
        list_deparments[employees[i]["department"]] = []
        list_deparments[employees[i]["department"]].append(employees[i])

print(list_deparments)








