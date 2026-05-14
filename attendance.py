import csv
from datetime import date

def mark_attendance():
    employee_id = input("Enter employee ID: ")
    status = input("Enter status (Present/Absent/Leave): ").strip().capitalize()

    if status not in ["Present", "Absent", "Leave"]:
       print("Invalid attendance status!")
    return
    today = date.today()

    with open("attendance.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([employee_id, today, status])

    print("Attendance marked successfully!")

def view_attendance():
    with open("attendance.csv", "r") as file:
        data = file.readlines()

        print("\n===== Attendance Records =====")

        for line in data:
            print(line.strip())    