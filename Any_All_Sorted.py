# li = [True, False, False, False]

# print(any(li))

# li2 = [0, 0, 0, 10]
# print(any(li2))

# marks = [90, 25, 30, 50]
# print(any(mark > 40 for mark in marks))

# nums = [True, True, True]
# print(all(nums))

# nums = [True, False, True]
# print(all(nums))

# nums = [10, 20, 30]
# print(all(nums))

# marks = [50, 60, 70, 80]
# result = all(mark >= 40 for mark in marks)
# print(result)

# marks = [20, 60, 70, 80]
# result = all(mark >= 40 for mark in marks)
# print(result)


nums = [50, 10, 30, 20]
print(sorted(nums))

nums = [50, 10, 30, 20]
print(sorted(nums, reverse=True))

names = ["Raj", "Amit", "Kiran"]
print(sorted(names))
names = ["Raj", "Amit", "Kiran"]
print(sorted(names, reverse=True))

names = ["Raj", "Amit", "Kiran", "Ram"]
print(sorted(names))

data = (5, 2, 8, 1)
print(sorted(data))

names = ["Python", "C", "Java", "JavaScript", "Html"]
print(sorted(names, key=len))

print(sorted(names, key=lambda x: x[-1]))


nums = [-10, 5, -2, 8]
print(sorted(nums, key=abs))

student = {"name": "Raj", "age": 20, "city": "Ahmedabad"}

print(sorted(student))

people = [
    {"name": "Raj", "age": 25},
    {"name": "Amit", "age": 20},
    {"name": "Kiran", "age": 30},
]

result = sorted(people, key=lambda x: x["age"])

print(result)

result = sorted(people, key=lambda x: x["name"])

print(result)

students = [("Raj", 80), ("Amit", 60), ("Kiran", 90)]

print(sorted(students, key=lambda x: x[1], reverse=True))

print(sorted("Mississippi"))

"""
Sort students by:
1. Marks in descending order.
2. Age in ascending order when marks are equal.
3. Name alphabetically when marks and age are equal.


"""

students = [
    {"name": "Amit", "marks": 90, "age": 18},
    {"name": "Jay", "marks": 90, "age": 17},
    {"name": "Riya", "marks": 85, "age": 19},
    {"name": "Neha", "marks": 90, "age": 17},
]

result = sorted(students, key=lambda s: (-s["marks"], s["age"], s["name"]))
print(result)

for s in result:
    print(s)
