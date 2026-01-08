#Ejercicio extra 3 diccionarios semana 5

products = [
    {"name": "Monitor", "category": "Electrónica", "price": 200},
    {"name": "Teclado", "category": "Electrónica", "price": 50},
    {"name": "Silla", "category": "Muebles", "price": 120},
    {"name": "Mesa", "category": "Muebles", "price": 180},
    {"name": "Mouse", "category": "Electrónica", "price": 25},
]

dict_products = {}

for i in range(len(products)):
    if products[i]["category"] not in dict_products:
        dict_products[products[i]["category"]] = 0
        dict_products[products[i]["category"]] += products[i]["price"]
    else:
        dict_products[products[i]["category"]] += products[i]["price"]

print(dict_products)