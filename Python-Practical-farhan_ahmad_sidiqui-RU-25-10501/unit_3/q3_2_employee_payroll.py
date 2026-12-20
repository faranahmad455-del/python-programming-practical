# Name: Farhan Ahmad Sidiqui
# Roll Number: RU-25-10501
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.2 - University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<14}{self.department:<12}{self.__class__.__name__:<18}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = 1.0 if self.attendance_pct >= 90 else self.attendance_pct / 100
        return self.base_salary * factor


def main():
    staff = [
        FullTimeEmployee(101, "Dr. Sharma", "CSE", 80000, bonus=10000),
        FullTimeEmployee(102, "Prof. Mehta", "Maths", 70000, 25, 12, 5000),
        PartTimeEmployee(201, "Anita Rao", "Physics", 800, 60),
        PartTimeEmployee(202, "Rohit Jain", "CSE", 900, 45),
        Intern(301, "Neha Singh", "Admin", 15000, 95),
        Intern(302, "Karan Das", "Library", 12000, 72),
    ]

    print("=" * 62)
    print("MONTHLY PAYROLL REPORT")
    print("=" * 62)
    print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Type':<18}{'Salary':>10}")
    total = 0
    for e in staff:  # polymorphism: same call, different behaviour
        salary = e.calculate_salary()
        total += salary
        print(f"{e.display_info()}{salary:>10,.2f}")
    print("-" * 62)
    print(f"{'Total expenditure':<50}{total:>12,.2f}")


if __name__ == "__main__":
    main()
