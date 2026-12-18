import customtkinter as ctk
app = ctk.CTk()
app.title("My calculator")
app.geometry("320x500")
display = ctk.CTkEntry(app, font=("Arial", 20), height=70, justify="left")
display.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="ew")
def press(char):
    display.insert("end", char)
buttons = [
    "c", "(", ")", "/",
    "7", "8", "9", "*",
    "4", "5", "6", "-",   
    "1", "2", "3", "+",
    "0", ".", "=", 
]
for i, char in enumerate(buttons):
    btn = ctk.CTkButton(app, text=char, width=60, height=60,
                         command=lambda c=char: press(c))
    btn.grid(row=i // 4+1, column=i % 4, padx=5, pady=5)
for col in range(4):
    app.grid_columnconfigure(col, weight=1)
app.mainloop()