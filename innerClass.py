class Outer:
    def __init__(self):
        print("Outer Class init method")

    class Inner:
        def __init__(self):
            print("Inner Class init method")

        def display(self):
            print("Display from inner class")

    def sayHi(self):
        print("Hello from outer class")


# o = Outer()
# o.sayHi()

# i = o.Inner()
# i.display()

i = Outer.Inner()
i.display()


class College:
    def __init__(self, name):
        self.name = name

    class Student:
        def __init__(self, sname, marks):
            self.sname = sname
            self.marks = marks

        def show(self):
            print(self.sname, self.marks)


c = College("007 College")
s = College.Student("Ram", 90)

print(c.name)
s.show()
