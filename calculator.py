import tkinter as tk

# Create window
root = tk.Tk()
root.title("Modern Calculator")
root.geometry("320x450")
root.config(bg="#e6e6d4")

expression = ""

# Entry display (using GRID, not pack)
entry = tk.Entry(root, font=("Arial", 24), bd=0,
                 bg="#e6e6d4", justify="right")
entry.grid(row=0, column=0, columnspan=4,
           ipadx=8, ipady=20, padx=10, pady=10)

# Functions
def press(num):
    global expression
    expression += str(num)
    entry.delete(0, tk.END)
    entry.insert(0, expression)

def equal():
    global expression
    try:
        result = str(eval(expression))
        entry.delete(0, tk.END)
        entry.insert(0, result)
        expression = result
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
        expression = ""

def clear():
    global expression
    expression = ""
    entry.delete(0, tk.END)

def backspace():
    global expression
    expression = expression[:-1]
    entry.delete(0, tk.END)
    entry.insert(0, expression)

def plus_minus():
    global expression
    try:
        if expression:
            expression = str(-1 * float(expression))
            entry.delete(0, tk.END)
            entry.insert(0, expression)
    except:
        pass

def percent():
    global expression
    try:
        expression = str(float(expression) / 100)
        entry.delete(0, tk.END)
        entry.insert(0, expression)
    except:
        pass

# Button creation
def create_button(text, command, bg="#dcdcc8"):
    return tk.Button(root, text=text, command=command,
                     font=("Arial", 14),
                     width=5, height=2,
                     bg=bg, fg="black",
                     bd=0)

# Buttons layout
buttons = [
    ('AC', clear, "#a8d5ba"), ('⌫', backspace, "#a8d5ba"),
    ('+/-', plus_minus, "#a8d5ba"), ('/', lambda: press('/'), "#a8d5ba"),

    ('7', lambda: press('7')), ('8', lambda: press('8')),
    ('9', lambda: press('9')), ('', lambda: press(''), "#a8d5ba"),

    ('4', lambda: press('4')), ('5', lambda: press('5')),
    ('6', lambda: press('6')), ('-', lambda: press('-'), "#a8d5ba"),

    ('1', lambda: press('1')), ('2', lambda: press('2')),
    ('3', lambda: press('3')), ('+', lambda: press('+'), "#a8d5ba"),

    ('%', percent), ('0', lambda: press('0')),
    ('.', lambda: press('.')), ('=', equal, "#8e4472")
]

# Place buttons using grid
row = 1
col = 0

for btn in buttons:
    text = btn[0]
    cmd = btn[1]
    color = btn[2] if len(btn) > 2 else "#dcdcc8"

    button = create_button(text, cmd, color)
    button.grid(row=row, column=col, padx=8, pady=8)

    col += 1
    if col > 3:
        col = 0
        row += 1

# Run app
root.mainloop()