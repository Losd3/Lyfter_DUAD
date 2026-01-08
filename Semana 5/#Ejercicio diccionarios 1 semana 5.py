#Ejercicio diccionarios 1 semana 5 

hotel_name = "Riu"
hotel_stars  = 5



hotel_info = {
    "nombre": hotel_name,
    "stars_number": hotel_stars,
    "rooms": [
    {
        "number": 1,
        "floor": 3,
        "price": 250

    }]
}

for k, v in hotel_info.items():
    print(k,v)