# #File Handling

# f=open("welcome.txt","w")
# f.write("Welcome to Python Programming\n")
# print("created")
# f.close()

# f=open("student.txt","w")
# f.write("student name: Mathiraj\n")
# f.write("Department : CSE\n")
# f.write("Age-20\n")
# f.write("Mark-95")
# print("created")
# f.close()

# f=open("student.txt","r")
# data = f.readlines()
# print(data)
# f.close()

# f=open("student.txt","a")
# f.write("\n ph.no:9360158148")
# f=open("student.txt","r")
# data = f.readlines()
# print(data)
# f.close()

# import os
# print(os.path.exists("student.txt"))

# import os
# file="student.txt"
# if os.path.exists(file):
#     os.remove(file)
#     print("file deleted successfully")
# else:
#     print("file not exist")

# f=open("student.txt","r")
# for line in f:
#     print(line.strip())
# f.close()

# with open("student.txt","w") as f:
#     f.write("Hello\n"
#             "Hii\n"
#             "Thanks\n")
# with open("student.txt","r") as f:
#     print(f.read())

# with open("student.txt","r") as f:
#     a=f.read()
#     b=a.strip()
# print("Total:",len(a))

# with open("student.txt","r") as f:
#     a=f.read()
#     b=a.split()
# print("Total:",len(b))

# count=0
# with open("student.txt","r") as f:
#     for line in f:
#         count+=1
#         print(count)

# with open("student.txt","r") as f:
#     for line in f:
#         for char in line:
#             if char == "a":
#                 count+=1
# print(count)

# f=open("student names.txt","w")
# f.write("std 1.ajith\n")
# f.write("std 2.madhu\n")
# f.write("std 3.maha\n")
# f.write("std 4.naga\n")
# f.write("std 5.kanisk\n")
# f.close()
# f = open("student names.txt", "r")
# for name in f:
#     print(name.strip())

# f=open("student.txt","r")
# for line in f:
#     if "python"in line:
#         print(line.strip())
# f.close()

# a=int(input("enter the number"))
# print(a)

# a=int(input("enter a number:"))
# b=int(input("enter another number:"))
# if a%b==0 and b%a==0:
#     print("a and b are equal")
# else:
#     print("a and b are not equal")

# a = 90
# b = "python"
# print(a + b)

# a=[2,4,6,8,10]
# print(a[10])

# a={"Name":"Mathi","Course":"CSE"}
# print(a["Age"])

# age=int(input("enter age:"))
# if age<18:
#     raise ValueError ("Cant register")
# else:
#     print("Registered")

# a=int("hello world")
# except ValueError:
#       print("Invalid input")
# except ZeroDivisionError:
#       print("Not Allowed")
