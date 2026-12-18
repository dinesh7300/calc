import tkinter as tk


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


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.calc = Calculator()

        self.display = tk.Entry(
            root,
            width=16,
            font=("Arial", 24),
            borderwidth=8,
            relief="flat",
            justify="right",
        )
        self.display.grid(row=0, column=0, columnspan=4)

        buttons = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "C", "0", "=", "+",
        ]

        row_val = 1
        col_val = 0

import tkinter as tk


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


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.calc = Calculator()

        self.display = tk.Entry(
            root,
            width=16,
            font=("Arial", 24),
            borderwidth=8,
            relief="flat",
            justify="right",
        )
        self.display.grid(row=0, column=0, columnspan=4)

        buttons = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "C", "0", "=", "+",
        ]

        row_val = 1
        col_val = 0

        for button in buttons:
            action = lambda x=button: self.on_button_click(x)
            tk.Button(root, text=button, width=5, height=2, command=action).grid(
                row=row_val, column=col_val
            )
            col_val += 1
            if col_val > 3:
                col_val = 0
                row_val += 1

    def on_button_click(self, char):
        if char == "C":
            self.display.delete(0, tk.END)
        elif char == "=":
            try:

                expression = self.display.get()

                result = eval(expression)

                self.display.delete(0, tk.END)

                self.display.insert(tk.END, str(result))
            except Exception:
                self.display.delete(0, tk.END)

                self.display.insert(tk.END, "Error")
        else:
            self.display.insert(tk.END, char)


if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
