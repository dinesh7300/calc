class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Zero division error.")
        return a / b

if  __name__ == " __main__":
	calc = Calculator()
	print ("3 +5 =", calc.add(3, 5))
