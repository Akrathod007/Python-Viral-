from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Circle(Shape):
    def area(self):
        print("Circle Area")


class Square(Shape):
    def area(self):
        print("Square Area")


c = Circle()
s = Square()
c.area()
s.area()
# s = Shape()
# s.area()
