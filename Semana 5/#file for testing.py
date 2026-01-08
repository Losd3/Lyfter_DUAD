#file for testing 

employees = [
    {
        "name": "Ana",
        "salary": 1000,
        "address": {
            "city": "Madrid",
            "zipcode": 28001
        }
    },
    {
        "name": "Luis",
        "salary": 1500,
        "address": {
            "city": "Barcelona",
            "zipcode": 8001
        }
    }
]

for emp in employees:
    print(emp["address"]["city"])
