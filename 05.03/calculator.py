import tkinter as tk
from tkinter import messagebox
import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("деление на ноль")
    return a / b

def power(a, b):
    return a ** b

def square_root(a):
    if a < 0:
        raise ValueError("корень из отрицательного числа")
    return math.sqrt(a)

def factorial(a):
    if a < 0:
        raise ValueError("факториал только для положительных чисел")
    return math.factorial(int(a))

#интерфейс

class Calculator(tk.Frame):
    def __init__(self, root):
        super().__init__(root)
        self.memory = 0.0
        self.current_expression = "0"
        self.build_ui()

    def build_ui(self):
        # Дисплей
        self.lbl = tk.Label(self, text=self.current_expression, font=("Times New Roman", 21, "bold"), bg="#DCBFD9", foreground="#96739F", anchor="e")
        self.lbl.place(x=11, y=50, width=460, height=50)

        # Кнопки
        # Добавлены кнопки памяти (M+, MR, MC)
        btns = ["MC", "MR", "M+", "C", "DEL", "7", "8", "9", "/", "√", "4", "5", "6", "*", "x^2","1", "2", "3", "-", "!","(", "0", ")", "+", "="]

        x = 10
        y = 140
        for bt in btns:
            com = lambda x=bt: self.on_button_click(x)
            # Цвета для разных групп кнопок
            bg_color = "#aea0d1"
            if bt in ["MC", "MR", "M+"]:
                bg_color = "#CA9DC6"
            elif bt in ["=", "C", "DEL"]:
                bg_color = "#B58DB1"
                
            tk.Button(self, text=bt, bg=bg_color,font=("Times New Roman", 15),command=com).place(x=x, y=y,width=88,height=60)
            x += 93
            if x > 450:
                x = 10
                y += 65

    def on_button_click(self, char):
        try:
            if char == "C":
                self.current_expression = "0"
            
            elif char == "DEL":
                if len(self.current_expression) > 1:
                    self.current_expression = self.current_expression[:-1]
                else:
                    self.current_expression = "0"
            
            #операции с памятью
            elif char == "MC": # Memory Clear
                self.memory = 0.0
            elif char == "MR": # Memory Read
                self.current_expression = str(self.memory)
            elif char == "M+": # Memory Add
                self.memory += float(self.current_expression)
                
            #специальные операции
            elif char == "√":
                val = float(self.current_expression)
                self.current_expression = str(square_root(val))
            
            elif char == "x^2":
                val = float(self.current_expression)
                self.current_expression = str(power(val, 2))
            
            elif char == "!":
                val = float(self.current_expression)
                self.current_expression = str(factorial(val))
                
            elif char == "=":
                expr = self.current_expression.replace("^", "**")
                allowed = set("0123456789+-*/(). ")
                if not set(expr).issubset(allowed):
                    raise ValueError("Недопустимые символы")
                result = eval(expr)
                self.current_expression = str(result)
            
            else:
                # Ввод цифр и базовых операторов
                if self.current_expression == "0" and char not in "+-*/":
                    self.current_expression = char
                else:
                    self.current_expression += char
                    
        except ZeroDivisionError:
            messagebox.showerror("Ошибка", "Деление на ноль")
            self.current_expression = "0"
        except ValueError as e:
            messagebox.showerror("Ошибка", str(e))
            self.current_expression = "0"
        except Exception:
            messagebox.showerror("Ошибка", "Некорректное выражение")
            self.current_expression = "0"

        self.update_display()

    def update_display(self):
        self.lbl.configure(text=self.current_expression)


if __name__ == '__main__':
    root = tk.Tk()
    root["bg"] = "#9590ad"
    root.geometry("500x550")
    root.title("Калькулятор")
    app = Calculator(root)
    app.pack(fill="both", expand=True)
    root.mainloop()