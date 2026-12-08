import time

# start = time.time()
# for i in range(1, 100000000):
#     pass
# end = time.time()

# print("Excution Time :", (end - start))

# print("Hello")
# time.sleep(5)
# print("Bye")

# for i in range(1, 6):
#     print(i)
#     time.sleep(1)

print(time.time())
print(time.ctime())
print(time.ctime(0))

current = time.localtime()
print(current)
