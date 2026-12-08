a = 10
b = 20

print(a)
print(b)
print(type(a))
print(type(b))

print(a + b)


class Demo:
    # def sayHi(self):
    #     print("Hello")
    def __str__(self):
        return "Hello"


d = Demo()
print(d)


class Student:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Student Name: {self.name}"


s = Student("Ram")
print(s)


class Student:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Student('{self.name}')"


s = Student("Ram")
print(s)


class MyList:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)


obj = MyList([1, 2, 3, 4])
print(len(obj))


class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value


n1 = Number(10)
n2 = Number(20)

print(n1 + n2)  # n1.__add__(n2)


class Demo:
    def __call__(self):
        print("Object is called like function")


d = Demo()
d()

"""
a = 5 + 4j
b = 3 + 5j
c = 8 + 9j
"""


class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def display(self):
        print(f"{self.real} + {self.img}j")

    def __add__(self, other):
        c = Complex(0, 0)
        c.real = self.real + other.real
        c.img = self.img + other.img
        return c


c1 = Complex(3, 6)
c2 = Complex(4, 2)

c1.display()
c2.display()

c3 = c1 + c2  # c1.__add__(c2)
c3.display()
