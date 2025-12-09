import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.resizable(False, False)

        self.expression = ""

        self.display = tk.Entry(root, font=("Arial", 20), bd=8, relief="ridge", justify="right")
        self.display.grid(row=0, column=0, columnspan=4, ipadx=10, ipady=10, padx=5, pady=5)

        buttons = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
            ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
            ("C", 5, 0), ("(", 5, 1), (")", 5, 2), ("←", 5, 3)
        ]

        for (text, row, col) in buttons:
            btn = tk.Button(
                root,
                text=text,
                width=5,
                height=2,
                font=("Arial", 16),
                command=lambda t=text: self.on_button_click(t)
            )
            btn.grid(row=row, column=col, padx=3, pady=3)

    def on_button_click(self, char):
        if char == "=":
            self.calculate()
        elif char == "C":
            self.expression = ""
            self.update_display()
        elif char == "←":
            self.expression = self.expression[:-1]
            self.update_display()
        else:
            self.expression += char
            self.update_display()

    def calculate(self):
        try:
            result = str(eval(self.expression))
            self.expression = result
            self.update_display()
        except:
            self.expression = ""
            self.display.delete(0, tk.END)
            self.display.insert(0, "Error")

    def update_display(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)


if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
