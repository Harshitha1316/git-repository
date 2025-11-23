class Counter:
    def __init__(self, n):
        self.n = n

    def countdown(self):
        while self.n > 0:
            print(self.n)
            self.n -= 1
        return "Done!"

obj = Counter(5)
obj.countdown()
