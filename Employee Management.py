class EmployeeSystem:
    def __init__(self):
        self.employees = []

    def add_employee(self, name, salary):
        try:
            if salary < 0:
                raise ValueError("Salary cannot be negative")
            self.employees.append({"name": name, "salary": salary})
        except Exception as e:
            print(e)

    def show_all(self):
        for e in self.employees:
            print(e)

system = EmployeeSystem()
system.add_employee("Arun", 30000)
system.add_employee("Maya", -5000)
system.show_all()
