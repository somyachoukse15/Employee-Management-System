"""Command-line Employee Management System with CSV-backed storage."""
import csv
import math
from pathlib import Path

DATA_FILE = Path(__file__).with_name("employee.txt")
FIELDS = ["name", "designation", "salary", "experience"]


def load_employees():
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file, fieldnames=FIELDS))


def save_employees(employees):
    with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerows(employees)


def display_employees():
    employees = load_employees()
    if not employees:
        print("\nNo employee records found.")
        return
    print("\nEMPLOYEE RECORDS")
    print("-" * 65)
    for index, employee in enumerate(employees, start=1):
        print(
            f"{index}. {employee['name']} | {employee['designation']} | "
            f"Salary: {employee['salary']} | Experience: {employee['experience']} years"
        )


def collect_employee():
    name = input("Employee name: ").strip()
    designation = input("Designation: ").strip()
    if not name or not designation:
        print("Name and designation cannot be empty.")
        return None

    try:
        salary = float(input("Monthly salary: ").strip())
        experience = float(input("Years of experience: ").strip())
        if (
            not math.isfinite(salary)
            or not math.isfinite(experience)
            or salary < 0
            or experience < 0
        ):
            raise ValueError
    except ValueError:
        print("Enter valid, finite, non-negative numbers for salary and experience.")
        return None

    return {
        "name": name,
        "designation": designation,
        "salary": f"{salary:g}",
        "experience": f"{experience:g}",
    }


def add_employee():
    employee = collect_employee()
    if employee is None:
        return
    employees = load_employees()
    employees.append(employee)
    save_employees(employees)
    print("Employee added successfully.")


def update_employee():
    employees = load_employees()
    name = input("Enter the employee name to update: ").strip()
    matches = [
        index for index, item in enumerate(employees)
        if item["name"].casefold() == name.casefold()
    ]
    if not matches:
        print("Employee not found.")
        return
    if len(matches) > 1:
        print("More than one employee has that name. Please use a unique name before updating.")
        return

    updated = collect_employee()
    if updated is None:
        return
    employees[matches[0]] = updated
    save_employees(employees)
    print("Employee updated successfully.")


def remove_employee():
    employees = load_employees()
    name = input("Enter the employee name to remove: ").strip()
    remaining = [item for item in employees if item["name"].casefold() != name.casefold()]
    if len(remaining) == len(employees):
        print("Employee not found.")
        return
    save_employees(remaining)
    print(f"Removed {len(employees) - len(remaining)} matching employee record(s).")


def main():
    actions = {
        "1": display_employees,
        "2": add_employee,
        "3": update_employee,
        "4": remove_employee,
    }
    while True:
        print("\nEMPLOYEE MANAGEMENT SYSTEM")
        print("1. View employees")
        print("2. Add employee")
        print("3. Update employee")
        print("4. Remove employee")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()
        if choice == "5":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please select a number from 1 to 5.")


if __name__ == "__main__":
    main()
