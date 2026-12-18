import customtkinter as ctk
app = ctk.CTk()
app.title("My calculator")
app.geometry("320x500")
display = ctk.CTkEntry(app, font=("Arial", 20), height=70, justify="left")
display.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="ew")
def press(char):
    display.insert("end", char)
button_7 = ctk.CTkButton(app, text="7", width=60, height=60, command=lambda: press("7"))
button_7.grid(row=1, column=0, padx=5, pady=5)
for col in range(4):
    app.grid_columnconfigure(col, weight=1)
app.mainloop()