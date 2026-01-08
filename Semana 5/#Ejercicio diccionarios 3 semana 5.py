#Ejercicio diccionarios 3 semana 5

list_of_keys = ["access_level", "age"]
employee = {"name": "John", "email": "john@ecorp.com", "access_level": 5, "age": 28}

for i in list_of_keys:
    del employee[i]

print(employee)