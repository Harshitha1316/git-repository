class UniqueNames:
    def __init__(self, names):
        self.names = set(names)

    def show(self):
        return self.names

obj = UniqueNames(["ram", "sam", "ram"])
print(obj.show())

