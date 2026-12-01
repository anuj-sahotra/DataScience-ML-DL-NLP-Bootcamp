class Point:
    
    def __init__(self, x, y):
        self.x_cod = x
        self.y_cod = y
        
    def __str__(self):
        return f"Coordinates : <{self.x_cod},{self.y_cod}>"
    
    def euclidean_distance(self, other):
        return f"Euclidean distance : {((self.x_cod - other.x_cod) ** 2 + (self.y_cod - other.y_cod) ** 2)** 0.5:.2f}"
    
    def distance_from_origin(self):
        return f"Distnace from origin : {self.euclidean_distance(Point(0, 0))}"
    
class Line:
    
    def __init__(self, A, B, C):
        self.A = A
        self.B = B
        self.C = C
        
    def __str__(self):
        return f"Line : {self.A}x + {self.B}Y + {self.C} = 0"
    
    def point_on_line(line, point):
        if line.A*point.x_cod + line.B*point.y_cod + line.C  == 0:
            return "Lies on line."
        else:
            return "Doesn't Lies on line."
        
    def shortest_distance(line, point):
        return f"Shortest distance : {abs(line.A*point.x_cod + line.B*point.y_cod + line.C) / (line.A**2 + line.B**2)**0.5}"
    
p1 = Point(3, 4)
p2 = Point(5, 6)
print(p1)
print(p1.euclidean_distance(p2))
print(p1. distance_from_origin())

p = Point(1, 2)
l1 = Line(1, 1, -3)
print(l1)

print(l1.point_on_line(p))
print(l1.shortest_distance(p))
print(l1.shortest_distance(p1))