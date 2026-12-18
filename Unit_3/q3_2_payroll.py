# Name: Rajeev Ranjan
# ERP: RU- 25 - 11103
# Course: B.Tech CSE (AI & ML in Association with IBM)
# Section: 3A
# Unit: 3
# Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<6}{self.name:<14}{self.department:<15}"
              f"{type(self).__name__:<20}{self.calculate_salary():>12,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return super().calculate_salary() + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        if not 0 <= attendance <= 1:
            raise ValueError("Attendance must be a fraction between 0 and 1.")
        self.attendance = attendance

    def calculate_salary(self):
        return self.base_salary * self.attendance


if __name__ == "__main__":
    staff = [
        FullTimeEmployee("E01", "Meera", "Physics", 45000, 9000, 4500, 1500),
        PartTimeEmployee("E02", "Arun", "Library", 350, 60),
        Intern("E03", "Asha", "Computing", 12000, 0.95),
    ]
    print("Monthly payroll")
    print(f"{'ID':<6}{'Name':<14}{'Department':<15}{'Role':<20}{'Pay (INR)':>12}")
    for employee in staff:
        employee.display_info()
    print(f"Total expenditure: INR {sum(e.calculate_salary() for e in staff):,.2f}")
