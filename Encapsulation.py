class Bank:
    def __init__(self):
        self.__balance = 1000

    def withdraw(self, amount):
        try:
            if amount > self.__balance:
                raise ValueError("Insufficient balance")
            self.__balance -= amount
            return self.__balance
        except Exception as e:
            return str(e)

obj = Bank()
print(obj.withdraw(1500))
