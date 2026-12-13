import os
import time
import calendar
import datetime
import winsound
import pyttsx3
import qrcode
tasks=[]
engine=pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()
def add_task():
    task=input("Enter Task Name: ")
    date=input("Enter Deadline (YYYY-MM-DD): ")
    tasks.append({
        "task":task,
        "date":date,
        "status":"Pending"
    })
    print("Task Added Successfully!")
def view_tasks():
    if len(tasks)==0:
        print("No Tasks Available")
        return
    print("TASK LIST")
    for i,task in enumerate(tasks, start=1):
        print(f"{i}.{task['task']}|{task['date']}|{task['status']}")
def generate_study_plan():
    if len(tasks)==0:
        print("No Tasks Available")
        return
    today=datetime.datetime.now().date()
    print("SMART STUDY PLAN")
    for task in tasks:
        deadline=datetime.datetime.strptime(
            task["date"],
            "%Y-%m-%d"
        ).date()
        days_left=(deadline-today).days
        if days_left<=3:
            priority="HIGH"
        elif days_left<=7:
            priority="MEDIUM"
        else:
            priority="LOW"
        print(
            f"{task['task']}-->{priority} PRIORITY"
        )
def show_calendar():
    year=int(input("Enter Year: "))
    month=int(input("Enter Month: "))
    print(calendar.month(year, month))
def set_alarm():
    seconds=int(input("Set Alarm Time (seconds): "))
    print("Alarm Started...")
    time.sleep(seconds)
    for i in range(5):
        winsound.Beep(1000, 500)
    print("Time Up!")
def voice_motivation():
    messages=[
        "Stay focused",
        "You can do it",
        "Keep learning",
        "Success comes through consistency",
        "Practice makes perfect"
    ]
    import random
    msg=random.choice(messages)
    print(msg)
    speak(msg)
def generate_qr():
    text="STUDENT PRODUCTIVITY ASSISTANT"
    for task in tasks:
        text+=(
            f"{task['task']} - "
            f"{task['date']} - "
            f"{task['status']}"
        )
    qr=qrcode.make(text)
    filename="StudyPlanQR.png"
    qr.save(filename)
    print(f"QR Code Saved as {filename}")
def mark_completed():
    view_tasks()
    if len(tasks)==0:
        return
    num=int(input("Enter Task Number: "))
    if 1<=num<=len(tasks):
        tasks[num-1]["status"]="Completed"
        print("Task Updated")
def progress_report():
    total=len(tasks)
    if total==0:
        print("No Tasks Available")
        return
    completed=0
    for task in tasks:
        if task["status"]=="Completed":
            completed+=1
    percentage=(completed/total)*100
    print("PROGRESS REPORT")
    print("Total Tasks :",total)
    print("Completed   :",completed)
    print("Progress    :",round(percentage,2),"%")
def system_info():
    print("SYSTEM INFORMATION")
    print("Operating System :",os.name)
    print("Current Directory :",os.getcwd())
while True:
    print("STUDENT PRODUCTIVITY ASSISTANT")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Generate Study Plan")
    print("4. Show Calendar")
    print("5. Set Alarm")
    print("6. Voice Motivation")
    print("7. Generate QR Code")
    print("8. Mark Task Completed")
    print("9. Progress Report")
    print("10. System Information")
    print("11. Exit")
    choice=int(input("Enter Choice: "))
    if choice==1:
        add_task()
    elif choice==2:
        view_tasks()
    elif choice==3:
        generate_study_plan()
    elif choice==4:
        show_calendar()
    elif choice==5:
        set_alarm()
    elif choice==6:
        voice_motivation()
    elif choice==7:
        generate_qr()
    elif choice==8:
        mark_completed()
    elif choice==9:
        progress_report()
    elif choice==10:
        system_info()
    elif choice==11:
        print("Thank You")
        speak("Thank you for using Student Productivity Assistant")
        break
    else:
        print("Invalid Choice")
