import tkinter as tk

# Create window
root = tk.Tk()
root.title("Modern Calculator")
root.geometry("320x450")
root.config(bg="#e6e6d4")

expression = ""

# Entry display
entry = tk.Entry(root, font=("Segoe UI Symbol", 24), bd=0,
                 bg="#e6e6d4", justify="right")
entry.grid(row=0, column=0, columnspan=4,
           ipadx=8, ipady=20, padx=10, pady=10)


def update_display():
    entry.delete(0, tk.END)
    entry.insert(0, expression)


def press(value):
    global expression
    expression += str(value)
    update_display()


def equal():
    global expression
    try:
        # Replace UI symbols before calculation
        exp = expression.replace('×', '*').replace('÷', '/')
        result = str(eval(exp))
        expression = result
    except:
        expression = ""
        entry.insert(0, "Error")
        return
    update_display()


def clear():
    global expression
    expression = ""
    update_display()


def backspace():
    global expression
    expression = expression[:-1]
    update_display()


def plus_minus():
    global expression
    try:
        if expression:
            expression = str(-1 * float(expression))
            update_display()
    except:
        pass


def percent():
    global expression
    try:
        expression = str(float(expression) / 100)
        update_display()
    except:
        pass


def create_button(text, command, bg="#dcdcc8"):
    return tk.Button(root, text=text, command=command,
                     font=("Segoe UI Symbol", 14),
                     width=6, height=2,
                     bg=bg, fg="black",
                     bd=0)


# Buttons layout
buttons = [
    ('AC', clear, "#a8d5ba"), ('⌫', backspace, "#a8d5ba"),
    ('+/-', plus_minus, "#a8d5ba"), ('÷', lambda: press('÷'), "#a8d5ba"),

    ('7', lambda: press('7')), ('8', lambda: press('8')),
    ('9', lambda: press('9')), ('×', lambda: press('×'), "#a8d5ba"),

    ('4', lambda: press('4')), ('5', lambda: press('5')),
    ('6', lambda: press('6')), ('-', lambda: press('-'), "#a8d5ba"),

    ('1', lambda: press('1')), ('2', lambda: press('2')),
    ('3', lambda: press('3')), ('+', lambda: press('+'), "#a8d5ba"),

    ('%', percent), ('0', lambda: press('0')),
    ('.', lambda: press('.')), ('=', equal, "#8e4472")
]


row = 1
col = 0

for btn in buttons:
    text = btn[0]
    cmd = btn[1]
    color = btn[2] if len(btn) > 2 else "#dcdcc8"

    button = create_button(text, cmd, color)
    button.grid(row=row, column=col, padx=6, pady=6)

    col += 1
    if col > 3:
        col = 0
        row += 1


root.mainloop()

# Run app
root.mainloop()
