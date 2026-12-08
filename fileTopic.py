# file_obj = open("test.txt", "r")
# file_obj = open("C:\\Ansh WorkSpace\\Royal Batch\\test.txt", "r")
# data = file_obj.read()
# print(data)
# file_obj.close()

# f = open("demo.txt", "w")
# f.write("Namaste Duniya\n")
# f.write("maja Ma!\n")
# f.close()


# f = open("test2.txt", "a")
# f.write("Bye!!\n")
# f.close()


# f = open("newFile.txt", "x")
# f.close()

# f = open("test2.txt", "r")
# data = f.read()
# data = f.read(10)
# data = f.readline()
# print(data)
# data = f.readline()
# print(data)
# data = f.readline()
# print(data)

# data = f.readlines()
# print(data)
# f.close()

# f2 = open("C:\\Ansh WorkSpace\\Royal Batch\\newFile.txt", "w")
# f2.write("Ram\n")
# f2.write("Shyam\n")
# f2.write("Manan\n")

# data = ["Ram\n", "Shaym\n", "Manan\n" "Raj\n", "Priya\n"]

# f2.writelines(data)
# f2.close()

# f = open("test2.txt", "r")

with open("test2.txt", "r") as f:
    print(f.tell())
    data = f.read(5)
    print(data)
    print(f.tell())
    data = f.read(5)
    print(f.tell())
    print(data)
