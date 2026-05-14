import csv

def add_employee():
    employee_id = input("Enter employee ID: ").strip()

    with open("employees.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["employee_id"] == employee_id:
                print("Employee ID already exists!")
                return
            
    name = input("Enter employee name: ")
    department = input("Enter department: ")
    monthly_salary = input("Enter monthly salary: ").strip()
    if not monthly_salary.isdigit():
     print("Salary must be a number!")
    return

    with open("employees.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([employee_id, name, department, monthly_salary])

    print("Employee added successfully!")


def view_employees():

    try:
        with open("employees.csv", "r") as file:
            reader = csv.reader(file)

            print("\n===== Employee Records =====")
            print(f"{'ID':<10}{'Name':<15}{'Department':<15}{'Salary':<10}")
            print("-" * 50)

            next(reader)

            for row in reader:
                print(f"{row[0]:<10}{row[1]:<15}{row[2]:<15}{row[3]:<10}")

    except FileNotFoundError:
        print("employees.csv file not found!")

    except Exception as e:
        print("An error occurred:", e)


def search_employee():
    employee_id = input("Enter employee ID to search: ")

    found = False

    with open("employees.csv", "r") as file:
        data = file.readlines()

        print("\n===== Search Result =====")

        for line in data[1:]:
            employee = line.strip().split(",")

            if employee[0] == employee_id:
                print("Employee ID:", employee[0])
                print("Name:", employee[1])
                print("Department:", employee[2])
                print("Monthly Salary:", employee[3])
                found = True
                break

    if not found:
        print("Employee not found!")   

def delete_employee():
    employee_id = input("Enter employee ID to delete: ").strip()

    employees = []
    found = False

    with open("employees.csv", "r") as file:
        reader = csv.reader(file)
        employees = list(reader)

    with open("employees.csv", "w", newline="") as file:
        writer = csv.writer(file)

        for employee in employees:

            if employee[0] == employee_id:
                found = True
                continue

            writer.writerow(employee)

    if found:
        print("Employee deleted successfully!")

    else:
        print("Employee not found!")    


def update_employee():
    employee_id = input("Enter employee ID to update: ").strip()

    updated_employees = []
    found = False

    with open("employees.csv", "r") as file:
        reader = csv.reader(file)

        for employee in reader:

            if employee[0] == employee_id:
                print("Enter new details")

                new_name = input("New Name: ")
                new_department = input("New Department: ")
                new_salary = input("New Salary: ")

                updated_employees.append(
                    [employee_id, new_name, new_department, new_salary]
                )

                found = True

            else:
                updated_employees.append(employee)

    with open("employees.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(updated_employees)

    if found:
        print("Employee updated successfully!")

    else:
        print("Employee not found!")