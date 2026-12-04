#Smart Student Assistant
import os
import datetime as dt
import calendar as c
import pyttsx3
#from pyler import notification
import winsound
import webbrowser as wb
import qrcode
now = dt.datetime.now()

print("=============================")
print("   SMART STUDENT ASSISTANT   ")
print("=============================")
print("1. Add study task")
print("2. View All Tasks")
print("3. Search Task")
print("4. Update Task")
print("5. Delete Task")
print("6. Display Current Date and Time")
print("7. Display Monthly Calendar")
print("8. Check Pending and Overdue Tasks")
print("9. Voice Assistant")
print("10. Desktop Notification")
print("11. Play Alert Sound")
print("12. Open Educational Websites")
print("13. Generate QR Code")
print("14. File Handling Operations")
print("15. Exit")

while True:
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("1. add study task")
        tasks = []
        def add_task():
            name = input("Enter Task name:")
            date = input("Enter due date:")
            task = {"Name": name,
                    "date": date}
            tasks.append(task)
            print("Task Added Successfully !")
        add_task()
    elif choice == 2:
        print("2. view all task")
        tasks = []
        def view_task():
            if len(tasks) == 0:
                print("No task available")
            else:
                for task in tasks:
                    print("Tasks:", task["name"])
                    print("Date:", task["date"])
        view_task()
    elif choice == 3:
        print("3. search task")
        tasks = []
        def search_task():
            search = input("Enter task name:")
            found = False
            for task in tasks:
                if search.lower() in task["name"].lower():
                    print("Task:", task["name"])
                    print("Date:", task["date"])
                found = True
            if found == False:
                print("Task not found!")
        search_task()
    elif choice == 4:
        print("4. update task")
        tasks = []
        def update_task():
            print(tasks)
            n = int(input("Enter task number: "))
            new_task = input("Enter new task: ")
            tasks[n - 1]["name"] = new_task
            print("Task updated successfully!")
    elif choice == 5:
        print("5. delete task")
        def delete_task():
            print(tasks)
            n = int(input("Enter task number to delete: "))
            tasks.pop(n - 1)
            print("Task deleted successfully!")
        delete_task()
    elif choice == 6:
        print("6. display current date and time")
        print("Current date and time:", now.strftime("%d/%m/%Y, %H:%M:%S"))
    elif choice == 7:
        print("7. display monthly calender")
        month = int(input("Enter your month: "))
        year = int(input("Enter your year: "))
        print(c.month(year, month))
    elif choice == 8:
        print("8. check pending and overdue tasks")

    elif choice == 9:
        print("9. voice assistant")
        engine = pyttsx3.init()
        engine.setProperty('rate', 150)
        engine.say("voice assistant activated")
        engine.runAndWait()
    elif choice == 10:
         print("10. desktop notification")
        # notification.notify(
        #     title="Desktop Notification",
        #     message="Desktop Notification",
        #     timeout=10,)
    elif choice == 11:
        print("11. play alert sound")
        winsound.Beep(1000, 500)
        winsound.MessageBeep(winsound.MB_ICONASTERISK)
    elif choice == 12:
        print("12. open educational websites")
        print(wb.open("https://www.educationalweb.com/"))
    elif choice == 13:
        print("13. generate Qr code")
        website = "http://www.google.com"
        img = qrcode.make(website)
        img.save("qrcode.png")
        print("QR Code Generated")

    elif choice == 14:
        print("14. file handling operations")
    elif choice == 15:
        def exit_task():
            print("Thank you for using")
            print("SMART STUDENT ASSISTANT")
        exit_task()
        break
