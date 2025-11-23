class Marks:
    def __init__(self, marks):
        self.marks = marks

    def display(self):
        total = 0
        for m in self.marks:
            total += m
        return f"Total Marks = {total}"

obj = Marks([45, 50, 40])
print(obj.display())
