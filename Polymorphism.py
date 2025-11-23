class Square:
    def area(self, x):
        return x * x

class Circle:
    def area(self, r):
        return 3.14 * r * r

shapes = [Square(), Circle()]

for s in shapes:
    print(s.area(5))
