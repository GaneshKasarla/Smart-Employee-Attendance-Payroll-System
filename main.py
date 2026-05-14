from employee import add_employee, view_employees, search_employee, delete_employee, update_employee
from attendance import mark_attendance, view_attendance
from payroll import calculate_payroll

while True:
    print("\n===== Smart Employee Attendance & Payroll System =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Mark Attendance")
    print("4. View Attendance")
    print("5. Calculate Payroll")
    print("6. Search Employee")
    print("7. Delete Employee")
    print("8. Update Employee")
    print("9. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
     add_employee()

    elif choice == "2":
     view_employees()

    elif choice == "3":
     mark_attendance()

    elif choice == "4":
     view_attendance()

    elif choice == "5":
       calculate_payroll()
    elif choice == "6":
       search_employee()

    elif choice == "7":
       delete_employee()

    elif choice == "8":
      update_employee()

    elif choice == "9":
       print("Thank you for using the system!")
    break