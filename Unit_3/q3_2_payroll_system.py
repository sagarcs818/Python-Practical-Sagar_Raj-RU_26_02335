# Name: Sagar Raj
# Roll Number: RU-26-02335
# Unit: 3
# Question Number: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<7}{self.name:<16}{self.department:<12}"
                f"{self.__class__.__name__:<20}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary,
                 hra_percent=20, da_percent=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_percent = hra_percent
        self.da_percent = da_percent
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_percent / 100
        da = self.base_salary * self.da_percent / 100
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_percent):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_percent = attendance_percent

    def calculate_salary(self):
        factor = self.attendance_percent / 100
        return self.base_salary * factor


def main():
    employees = [
        FullTimeEmployee("FT101", "Dr. Sharma", "Computer", 60000, 25, 12, 5000),
        FullTimeEmployee("FT102", "Prof. Verma", "Physics", 55000, 20, 10, 3000),
        PartTimeEmployee("PT201", "Neha Singh", "Maths", 500, 80),
        PartTimeEmployee("PT202", "Arjun Rao", "Computer", 650, 60),
        Intern("IN301", "Riya Patel", "Computer", 12000, 90),
        Intern("IN302", "Kunal Das", "Physics", 10000, 75),
    ]

    print("=" * 76)
    print(f"{'MONTHLY PAYROLL REPORT':^76}")
    print("=" * 76)
    print(f"{'ID':<7}{'Name':<16}{'Dept':<12}{'Type':<20}{'Salary (Rs.)':>14}")
    print("-" * 76)

    total = 0
    for emp in employees:                      # polymorphism: same call, different result
        salary = emp.calculate_salary()
        total += salary
        print(f"{emp.display_info()}{salary:>14,.2f}")
    print("-" * 76)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<55}{total:>14,.2f}")
    print("=" * 76)


if __name__ == "__main__":
    main()
