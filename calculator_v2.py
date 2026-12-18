import customtkinter as ctk
app = ctk.CTk()
app.title("My calculator")
app.geometry("320x500")
display = ctk.CTkEntry(app, font=("Arial", 20), height=70, justify="left")
display.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="ew")
for col in range(4):
    app.grid_columnconfigure(col, weight=1)
app.mainloop()