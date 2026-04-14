import tkinter as tk
from logic import add, subtract, multiply, divide

expression = ""

def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

def clear():
    global expression
    expression = ""
    equation.set("")

def equal():
    global expression
    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("Error")
        expression = ""

root = tk.Tk()
root.title("Calculator")
root.geometry("320x420")
root.resizable(False, False)

equation = tk.StringVar()

entry = tk.Entry(root, textvariable=equation, font=("Arial", 20), bd=10, relief="sunken", justify="right")
entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=15)

buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3)
]

for (text,row,col) in buttons:
    if text == '=':
        btn = tk.Button(root, text=text, width=8, height=3, command=equal)
    else:
        btn = tk.Button(root, text=text, width=8, height=3, command=lambda t=text: press(t))
    btn.grid(row=row, column=col)

clear_btn = tk.Button(root, text="C", width=34, height=2, command=clear)
clear_btn.grid(row=5, column=0, columnspan=4)

root.mainloop()