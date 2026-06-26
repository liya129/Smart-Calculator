from tkinter import *
import math

# ================= WINDOW =================

root = Tk()
root.title("Smart Calculator 2026")
root.geometry("500x700")
root.configure(bg="#0F172A")
root.resizable(False, False)

expression = ""
history = []

# ================= FUNCTIONS =================

def press(value):
    global expression
    expression += str(value)
    display_var.set(expression)

def clear():
    global expression
    expression = ""
    display_var.set("")

def backspace():
    global expression
    expression = expression[:-1]
    display_var.set(expression)

def equal(event=None):
    global expression

    try:
        result = str(eval(expression))
        history.append(f"{expression} = {result}")

        history_box.delete(0, END)
        for item in reversed(history[-10:]):
            history_box.insert(END, item)

        display_var.set(result)
        expression = result

    except:
        display_var.set("Error")
        expression = ""

def square():
    global expression
    try:
        result = str(eval(expression) ** 2)
        display_var.set(result)
        expression = result
    except:
        display_var.set("Error")

def sqrt():
    global expression
    try:
        result = str(math.sqrt(eval(expression)))
        display_var.set(result)
        expression = result
    except:
        display_var.set("Error")

def sin_func():
    global expression
    try:
        result = str(math.sin(math.radians(eval(expression))))
        display_var.set(result)
        expression = result
    except:
        display_var.set("Error")

def cos_func():
    global expression
    try:
        result = str(math.cos(math.radians(eval(expression))))
        display_var.set(result)
        expression = result
    except:
        display_var.set("Error")

def tan_func():
    global expression
    try:
        result = str(math.tan(math.radians(eval(expression))))
        display_var.set(result)
        expression = result
    except:
        display_var.set("Error")

def log_func():
    global expression
    try:
        result = str(math.log10(eval(expression)))
        display_var.set(result)
        expression = result
    except:
        display_var.set("Error")

# ================= HEADING =================

Label(
    root,
    text="SMART CALCULATOR",
    bg="#0F172A",
    fg="#38BDF8",
    font=("Segoe UI", 24, "bold")
).pack(pady=15)

# ================= DISPLAY =================

display_var = StringVar()

Entry(
    root,
    textvariable=display_var,
    font=("Consolas", 24),
    justify="right",
    bg="#1E293B",
    fg="#F8FAFC",
    insertbackground="white",
    bd=0
).pack(fill="x", padx=20, ipady=18)

# ================= BUTTONS =================

btn_frame = Frame(root, bg="#0F172A")
btn_frame.pack(pady=15)

buttons = [
    ["C", "⌫", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    [".", "0", "=", "="]
]

for r, row in enumerate(buttons):
    for c, txt in enumerate(row):

        if txt == "C":
            cmd = clear
            color = "#EF4444"

        elif txt == "⌫":
            cmd = backspace
            color = "#8B5CF6"

        elif txt == "=":
            cmd = equal
            color = "#22C55E"

        elif txt == "%":
            cmd = lambda: press("/100")
            color = "#F97316"

        elif txt in "+-*/":
            cmd = lambda t=txt: press(t)
            color = "#F97316"

        else:
            cmd = lambda t=txt: press(t)
            color = "#334155"

        Button(
            btn_frame,
            text=txt,
            command=cmd,
            width=6,
            height=2,
            font=("Segoe UI", 16, "bold"),
            bg=color,
            fg="white",
            bd=0,
            activebackground=color,
            activeforeground="white",
            cursor="hand2"
        ).grid(row=r, column=c, padx=6, pady=6)

# ================= SCIENTIFIC PANEL =================

sci = Frame(root, bg="#0F172A")
sci.pack(pady=10)

Button(sci, text="√", command=sqrt, width=6, bg="#475569", fg="white").grid(row=0,column=0,padx=5,pady=5)
Button(sci, text="x²", command=square, width=6, bg="#475569", fg="white").grid(row=0,column=1,padx=5,pady=5)
Button(sci, text="sin", command=sin_func, width=6, bg="#475569", fg="white").grid(row=0,column=2,padx=5,pady=5)
Button(sci, text="cos", command=cos_func, width=6, bg="#475569", fg="white").grid(row=0,column=3,padx=5,pady=5)
Button(sci, text="tan", command=tan_func, width=6, bg="#475569", fg="white").grid(row=0,column=4,padx=5,pady=5)
Button(sci, text="log", command=log_func, width=6, bg="#475569", fg="white").grid(row=0,column=5,padx=5,pady=5)

# ================= HISTORY =================

Label(
    root,
    text="Calculation History",
    bg="#0F172A",
    fg="white",
    font=("Segoe UI", 12, "bold")
).pack()

history_box = Listbox(
    root,
    height=8,
    bg="#1E293B",
    fg="white",
    font=("Consolas", 10),
    bd=0
)
history_box.pack(fill="both", padx=20, pady=10)

# ================= FOOTER =================

Label(
    root,
    text="Developed using Python & Tkinter",
    bg="#0F172A",
    fg="gray"
).pack(side="bottom", pady=10)

# ================= KEYBOARD SUPPORT =================

root.bind("<Return>", equal)

root.mainloop()