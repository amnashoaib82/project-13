from abc import ABC, abstractmethod

class Polygon(ABC):
    def __init__(self):
        self._sides = []

    def set_sides(self, sides):
        self._sides = sides

    def get_sides(self):
        return self._sides

    @abstractmethod
    def area(self):
        pass

class Rectangle(Polygon):
    def area(self):
        length, width = self._sides
        return length * width

class Triangle(Polygon):
    def area(self):
        base, height = self._sides
        return 0.5 * base * height

class Square(Polygon):
    def area(self):
        side, = self._sides
        return side * side

shapes = []

rect = Rectangle()
rect.set_sides([10, 5])
shapes.append(rect)

tri = Triangle()
tri.set_sides([6, 4])
shapes.append(tri)

sq = Square()
sq.set_sides([7])
shapes.append(sq)

for shape in shapes:
    print(f"{shape.__class__.__name__} Area:", shape.area())
