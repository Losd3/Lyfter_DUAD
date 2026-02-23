

class Circle():
    def __init__(self, radius):
        self.radius = radius 

    def get_area(self):
        
        pi = 3.14 
        area = pi * (self.radius ** 2 )

        return area


def circles_creator():
    circle_count = []
    number_of_circles = int(input("Enter the number of circles you want to create: "))
    for n in range(number_of_circles):
        circle_r= int(input("Insert Radius: "))
        circle_count.append(Circle(circle_r))
        print(f"Circle Radius: {circle_r}")
        print(f"Area: {circle_count[n].get_area():.2f}")
        print("-" * 50)



circles_creator()