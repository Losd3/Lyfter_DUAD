
class Person():
    def __init__(self,name):
        
        self.name = name 



class Bus():
    def __init__(self,max_passengers):
        
        self.max_passengers = max_passengers 
        self.passengers = []

    def add_passengers(self,person):
        if len(self.passengers) < self.max_passengers:
            self.passengers.append(person)
            print(f"{person.name} Is on the bus now")
        else:
            print("There is not room for the new passenger! ")
        
    def remove_passenger(self,passenger):
        if passenger in  self.passengers:
            self.passengers.remove(passenger)
            print(f"{passenger.name} Is not on the bus anymore.")
            return passenger
        else:
            print("No passengers are going down! ")

        return None
    
bus = Bus(3)

person1 = Person("David")
person2 = Person("Hazel")
person3 = Person("Fran")

bus.add_passengers(person1)
bus.add_passengers(person2)
bus.add_passengers(person3)
bus.add_passengers(person2)

bus.remove_passenger(person2)

for person in bus.passengers:
    print(person.name)

