import customtkinter as ctk
import ast
import operator 
app = ctk.CTk()
app.title("DIGIT")
app.geometry("320x500")
display = ctk.CTkEntry(app, font=("Arial", 20), height=70, justify="left")
display.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="ew")
OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}

def safe_eval(expression):
    def walk(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](walk(node.left), walk(node.right))
        raise ValueError("Not allowed")
    return walk(ast.parse(expression, mode="eval").body)
def press(char):
    if char == "C":
        display.delete(0, "end")
    elif char == "=":
        calculate()
    elif char == "DEL":
        backspace() 
    else:
        display.insert("end", char)
def calculate():
            try:
                result= safe_eval(display.get())
                if isinstance(result, float) and result.is_integer():
                    result = int(result)
                display.delete(0, "end")
                display.insert("end", str(result))
            except Exception:
                display.delete(0, "end")
                display.insert(0, "Error")
def backspace():
    text = display.get()
    display.delete(0, "end")
    display.insert(0, text[:-1])
OPERATORS = ["/", "*", "-", "+", "="]
buttons = [
    "C", "(", ")", "/",
    "7", "8", "9", "*",
    "4", "5", "6", "-",
    "1", "2", "3", "+",
    "0", ".", "=", "DEL",
]
for i, char in enumerate(buttons):
    if char in OPERATORS:
        color = "#8442f5"
    elif char == "C":
        color = "#27def2"
    else:
        color = "#3d3221"

    btn = ctk.CTkButton(app, text=char, width=60, height=60,
                        corner_radius=20, font=("Arial", 18, "bold"),
                        fg_color=color,
                        command=lambda c=char: press(c))
    btn.grid(row=i // 4 + 1, column=i % 4, padx=5, pady=5)
app.bind("<Return>", lambda event: calculate())
app.bind("<Escape>", lambda event: press("C"))
display.focus()
app.mainloop()