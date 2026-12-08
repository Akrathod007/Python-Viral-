class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


s1 = Student("Ram", 90)
s2 = Student("Rahul", 80)

print(s1.name, s1.marks)
print(s2.name, s2.marks)


class Student:
    school_name = "ABC School"  # Class variable

    def __init__(self, name):
        self.name = name


s1 = Student("Ansh")
s2 = Student("Rahul")

print(s1.school_name)
print(s2.school_name)
print(Student.school_name)


class Demo:
    def show(self):
        x = 10  # Local variable
        print(x)


d = Demo()
d.show()


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(self.name, self.marks)


s1 = Student("Ram", 90)
s1.display()


class Student:
    school = "ABC School"

    def __init__(self, name):
        self.name = name

    @classmethod
    def change_school(cls, new_name):
        cls.school = new_name


print(Student.school)

Student.change_school("XYZ School")

print(Student.school)


class MathUtils:

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def mul(a, b):
        return a * b


print(MathUtils.add(5, 3))

print(MathUtils.mul(5, 10))
