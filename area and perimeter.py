class Circle:
    def __init__(self, radius):
        self.radius=radius
    def area(self): 
        return 22/7*self.radius*self.radius
    def perimeter(self): 
        return 2*22/7*self.radius
radius=int(input("Enter a number: "))
circle=Circle(radius)
print("The area is",circle.area())
print("The perimeter is",circle.perimeter())