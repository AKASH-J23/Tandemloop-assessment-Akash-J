class Calculator():
    def __init__(self, a: float, b: float):
        self.a = a
        self.b = b

    def add(self) -> float:
        return self.a + self.b
        
    def subtract(self) -> float:
        return self.a - self.b
    
    def multiply(self) -> float:
        return self.a * self.b
    
    def divide(self) -> float:
        if self.b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return self.a / self.b
    
ans: Calculator = Calculator(12, 8)
print(ans.add())
print(ans.subtract())
print(ans.multiply())
print(ans.divide())