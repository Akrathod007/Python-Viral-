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

# import os

# if os.path.exists("student.txt"):
#     print("File Exists")
# else:
#     print("File Not Found")

# os.remove("C:\\Ansh WorkSpace\\Royal Batch\\test.txt")

# os.rename("student.txt", "new.txt")

# try:
#     f = open("new.txt", "r")
#     print(f.read())

# except FileNotFoundError:
#     print("File Not Found")

# f = open("image1.jpeg", "rb")
# data = f.read()
# print(data)

# # f2 = open("cartoon.png", "wb")
# f2 = open("cartoon.pdf", "wb")
# f2.write(data)
# f.close()


# f = open("audio2.mp3", "rb")
# data = f.read()
# print(data)
# f.close()

# f2 = open("xyz.mp3", "wb")
# f2.write(data)
# f2.close()


# f = open("form.mp4", "rb")
# data = f.read()
# print(data)
# f.close()

# f2 = open("song.mp4", "wb")
# f2.write(data)
# f2.close()

# f = open("person.csv", "r")
# data = f.read()
# print(data)
# f.close()

# from PIL import Image

# # pip install PIL
# img = Image.open("image1.jpeg")
# img.show()


vowel = "aeiouAEIOU"
count = 0
with open("example1.txt", "r") as f, open("Demo.txt", "w") as f2:
    for i in f:
        print("i :", i)
        for j in i:
            print("j :", j)
            if j not in vowel:
                count += 1
print(count)


with open("example1.txt", "r") as f:
    text = f.read()
    lines = text.splitlines()
    words = text.split()
    print(lines)
    print(words)
    print("lines:", len(lines))
    print("words", len(words))
    print("chars", len(text))
