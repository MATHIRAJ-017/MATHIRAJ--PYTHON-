#MATH module
import math
print("The pi value is ",math.pi)
print("the factorial of 7 is ",math.factorial(7))
print("The square root of 225 is ",math.sqrt(225))
print("largest number :",max(1,2))
print("smallest number :",min(1,2))
print("the floor value of 8.7 is ",math.floor(8.7))
print("the celling value of 8.7 is ",math.ceil(8.7))
print("the lcm of 12 and 18 is ",math.lcm(12,18))
print("the remainder of 25 divided by 4",math.remainder(25,4))
import datetime

#Random module
import random as r
print("The random module is:",r.random())
print("the random interger btw 1 to100",r.randint(1,100))
print("number from 10to50 with step 5",r.randrange(10,50,5))
lists=["mathi","kavin","tamil","karthi","kathir","hari","boopathi","pugal","sathish","naga"]
print("the list of values select any five random:",r.choices(lists,k=5))
print("A simple dice :",r.randint(1,6))
print("Generate a random OTP is six digit",r.randint(100000,999999))

#Time module
import time as t
from calendar import leapdays

print("current datetime",t.ctime())
print(t.strftime("%H-%M-%S"))
print(t.strftime("%d-%m-%Y"))
print("Welcome")
t.sleep(5)
print("python")

#PywhatKit modlue
import pywhatkit as pk
print(pk.search("www.google.com"))
print(pk.playonyt("pyton"))
print(pk.info("python",lines=5,))
print(pk.sendwhatmsg(+918778139094,"hii",1,6))
print(pk.show_history())

#Datetime module
import datetime as dt
now = dt.datetime.now()
print(now)
print(now.date())
print(now.strfdate("%d-%m-%Y"))
print(now.strftime("%H:%M:%S"))
print(now.weekday())
print(now.microsecond)

#calender module
import calendar as c
# print(c.calendar(2027))
print(c.month(2026,11))
print(c.isleap(2028))
print(c.month_name[5])
print(c.monthrange(2028,2))
print(c.leapdays(2020,2030))

#webrowser module
import webbrowser as wb
print(wb.open('https://www.google.com'))
print(wb.open_new('https://www.hackerrank.com/'))
print(wb.open_new_tab('https://www.github.com/'))

#pillow module
from PIL import Image
img=Image.open(r"C:\Users\mathi\OneDrive\Pictures\image.jpg")
img.show()
img.rotate(90)
img.rotate(180)
img.save(r"C:\Users\mathi\OneDrive\Pictures\image.jpg")

# Random OTP Generator
import random as r
print("OTP:",r.randint(1234,5678))

# Digital clock
import datetime as dt
print(dt.datetime.now())

# Student Birthday Calendar
import calendar as cal
month=int(input("enter your birthday (month): "))
year=int(input("enter your birthday (year): "))
print(cal.month(year,month))
