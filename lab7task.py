# mathplotlib
#  Line plot
# import matplotlib.pyplot as plt
# student=["Mathi","Maha","Hari","Karthi","Boopathi"]
# marks=[90,60,70,65,95]
# plt.plot(student,marks)
# plt.title("Students mark")
# plt.show()

# month=["january","february","march","april","may","june"]
# temp=[92,94,95,93,94,92]
# plt.plot(month,temp)
# plt.title("monthly temperture")
# plt.xlabel("month")
# plt.ylabel("temperature")
# plt.show()

# subject=["tamil","english","maths","science","social"]
# marks=[90,60,70,65,95]
# plt.title("student marks")
# plt.plot(subject,marks)
# plt.xlabel("subject")
# plt.ylabel("marks")
# plt.show()

# bar plot

# subject=["tamil","english","maths","science","social"]
# marks=[90,60,70,65,95]
# plt.title("student marks")
# plt.bar(subject,marks)
# plt.xlabel("subject")
# plt.ylabel("marks")
# plt.show()

# product=["phone","laptop","tablet","airpod"]
# sales=[110,250,75,150]
# plt.title("Product sales")
# plt.bar(product,sales)
# plt.xlabel("Product")
# plt.ylabel("Sales")
# plt.show()

# department=["CSE","ECE","EEE","MECH","CIVIL"]
# student=[60,45,35,30,25]
# plt.bar(department,student)
# plt.title("number of students in 5 departments")
# plt.xlabel("department")
# plt.ylabel("number of Students")
# plt.show()

# scatter plot
# x = [2, 4, 6, 8, 10]
# y = [10, 20, 30, 40, 50]
# plt.scatter(x,y,color="red")
# plt.title("scatter plt")
# plt.show()

# study_hour=[2,4,6,8,10]
# exam_mark=[50,60,70,80,90]
# plt.scatter(study_hour,exam_mark,color="blue")
# plt.scatter(study_hour,exam_mark,color="red")
# plt.scatter(study_hour,exam_mark,color="green")
# plt.xlabel("Study Hour")
# plt.ylabel("Exam Mark")
# plt.show()

# Histrogram
# marks = [45, 55, 60, 65, 70, 75, 80, 85, 90, 95]
# plt.hist(marks)
# plt.show()

# ages=[18,23,25,27,29,35,38,46,49,51,58,65,67,69]
# plt.hist(ages)
# plt.show()

# marks = [45, 55, 60, 65, 70, 75, 80, 85, 90, 95]
# plt.hist(marks,bins=5)
# plt.show()

# Scipy

# from scipy import constants
# print("Speed of light",constants.c)
# print("Gravity:",constants.g)
# print("Pi:",constants.pi)
# print("graitational constant:",constants.gravitational_constant)

# statistical operation
# from scipy import stats
# marks = [50, 60, 70, 80, 90]
# print("Mean:",stats.tmean(marks))
# print("Mode:",stats.mode(marks))

# from scipy.optimize import minimize
# def f(x):
#     return x**2+5*x+6
# result = minimize(f, x0=0)
# print("Minimum value of x:", result.x[0])
# print("Minimum point:", result.x)

# from scipy.optimize import minimize
# def f(x):
#     return x**2-4*x+4
# result=minimize(f,x0=0)
# print("minimum value of x: ",result.x[0])
# print("minimum value of function: ",result.fun)

# from scipy.optimize import minimize
# def f(x):
#     return x**2+6*x+8
# result=minimize(f,x0=0)
# print("minimum value of x: ",result.x[0])
# print("minimum value of function: ",result.fun)

# Basic shapes
# import turtle

# t=turtle.Turtle()
# t.forward(150)
# turtle.done()

# t=turtle.Turtle()
# for i in range(3):
#     t.forward(120)
#     t.left(120)
# turtle.done()

#square

# t=turtle.Turtle()
# for i in range(4):
#     t.forward(150)
#     t.right(90)
# turtle.done()

#rectangle

# t=turtle.Turtle()
# for i in range(2):
#     t.forward(150)
#     t.right(90)
#     t.forward(150)
#     t.right(90)
#     t.forward(150)
# turtle.done()

#circle

# t=turtle.Turtle()
# t.circle(100)
# turtle.done()

#shape

# turtle.shape("turtle")
# turtle.forward(100)
# turtle.done()
# turtle.shape("arrow")
# turtle.forward(100)
# turtle.done()
# turtle.shape("circle")
# turtle.forward(100)
# turtle.done()

#spiral

# t=turtle.Turtle()
# color=["red","Green","blue","yellow"]
# for i in range(36):
#     t.color(color[i%4])
#     t.forward(100)
#     t.right(100)
#     t.right(90)
# turtle.done()

#hexagon

# t=turtle.Turtle()
# for i in range(6):
#     t.forward(100)
#     t.right(60)
# turtle.done()

#pentagon

# t=turtle.Turtle()
# for i in range(5):
#     t.forward(100)
#     t.right(72)
# turtle.done()

#star

# t=turtle.Turtle()
# for i in range(5):
#     t.forward(150)
#     t.right(144)
# turtle.done()

# flower using circle

# t=turtle.Turtle()
# colors = ["red","orange","yellow","green","blue","purple"]
# for c in colors:
#     t.color(c)
#     t.circle(50)
#     t.end_fill()
#     t.right(60)
# turtle.done()

#Mini projects
#student marks visualization
# import matplotlib.pyplot as plt
# names = []
# marks = []
# for i in range(5):
#     name = input("Enter student name: ")
#     mark = int(input("Enter marks: "))
#     names.append(name)
#     marks.append(mark)
# plt.bar(names, marks)
# plt.title("Student Marks Visualization")
# plt.xlabel("Student Names")
# plt.ylabel("Marks")
# plt.show()

#Monthly sales analysis
#Line plot
# import matplotlib.pyplot as plt
# month=["January","February","March","April","May","June"]
# sales=[34,56,67,78,89,90]
# plt.plot(sales,month)
# plt.title("Monthly Sales")
# plt.xlabel("sales")
# plt.ylabel("month")
# plt.show()

# #Bar plot
# import matplotlib.pyplot as plt
# month=["January","February","March","April","May","June"]
# sales=[34,56,67,78,89,90]
# plt.bar(sales,month)
# plt.title("Monthly Sales")
# plt.xlabel("sales")
# plt.ylabel("month")
# plt.show()

#Student Performance Analysis
# from scipy import stats
# import matplotlib.pyplot as plt
# marks=[23,34,45,56,78,67,89,98,39,73]
# print("mean:",stats.tmean(marks))
# print("mode:",stats.mode(marks))
# plt.hist(marks)
# plt.show()

