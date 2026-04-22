class area:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def calculate_area(self):
        return self.length * self.breadth

    def calculate_perimeter(self):
        return 2*(self.length + self.breadth)

#example usage
rectangle = area (1, 2) 
print (f'area: {rectangle.calculate_area()}')
print (f'perimeter: {rectangle.calculate_perimeter()}')
