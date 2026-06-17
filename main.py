class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        if self.b == 0:
            raise ValueError("Bo'linmaning nomeri 0 ga teng bo'lishi mumkin emas")
        return self.a / self.b

# Misol:
calculator = Calculator(10, 2)
print(calculator.add())  # 12
print(calculator.subtract())  # 8
print(calculator.multiply())  # 20
print(calculator.divide())  # 5.0

# Bo'linmaning nomeri 0 ga teng bo'lishi mumkin emas:
try:
    calculator = Calculator(10, 0)
    print(calculator.divide())
except ValueError as e:
    print(e)  # Bo'linmaning nomeri 0 ga teng bo'lishi mumkin emas
