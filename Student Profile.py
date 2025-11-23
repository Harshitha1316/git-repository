class Student:
    def __init__(self, name, age, dept):
        self.data = {"name": name, "age": age, "dept": dept}

    def get_info(self):
        if self.data["age"] >= 18:
            return self.data
        else:
            return "Student is a minor"

obj = Student("Harshitha", 19, "CSE")
print(obj.get_info())
