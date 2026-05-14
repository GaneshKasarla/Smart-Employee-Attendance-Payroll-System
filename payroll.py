import csv

import csv

def calculate_payroll():

    employee_id = input("Enter employee ID: ").strip()

    monthly_salary = None

    with open("employees.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["employee_id"].strip() == employee_id:
                monthly_salary = float(row["monthly_salary"])
                break

    if monthly_salary is None:
        print("Employee not found!")
        return

    present_days = 0
    absent_days = 0
    leave_days = 0

    with open("attendance.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:

            if row["employee_id"].strip() == employee_id:

                status = row["status"].strip().lower()

                if status == "present":
                    present_days += 1

                elif status == "absent":
                    absent_days += 1

                elif status == "leave":
                    leave_days += 1

    salary_per_day = monthly_salary / 30

    final_salary = salary_per_day * present_days

    print("\n===== Payroll Details =====")
    print(f"Employee ID   : {employee_id}")
    print(f"Monthly Salary: {monthly_salary}")
    print(f"Present Days  : {present_days}")
    print(f"Absent Days   : {absent_days}")
    print(f"Leave Days    : {leave_days}")
    print(f"Salary/Day    : {round(salary_per_day, 2)}")
    print(f"Final Salary  : {round(final_salary, 2)}")
    
    