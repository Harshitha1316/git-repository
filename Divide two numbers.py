class Divider:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def divide(self):
        try:
            if self.b == 0:
                raise ZeroDivisionError("Cannot divide by zero!")
            return self.a / self.b
        except Exception as e:
            return f"Error: {e}"

obj = Divider(10, 0)
print(obj.divide())
