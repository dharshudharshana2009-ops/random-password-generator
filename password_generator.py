import tkinter as tk
from tkinter import messagebox
import random
import string
import pyperclip

def generate_password():
    try:
        length = int(length_entry.get())

        if length < 8:
            messagebox.showerror("Error", "Password must be at least 8 characters.")
            return

        chars = ""

        if var_letters.get():
            chars += string.ascii_letters
        if var_numbers.get():
            chars += string.digits
        if var_symbols.get():
            chars += string.punctuation

        if not chars:
            messagebox.showerror("Error", "Select at least one option.")
            return

        password = ""
        for i in range(length):
            password += random.choice(chars)

        result_entry.delete(0, tk.END)
        result_entry.insert(0, password)

        if var_copy.get():
            pyperclip.copy(password)

    except:
        messagebox.showerror("Error", "Invalid input.")

# ---- GUI ----
app = tk.Tk()
app.title("Password Generator")
app.geometry("350x300")

tk.Label(app, text="Password Length").pack()
length_entry = tk.Entry(app)
length_entry.pack()

var_letters = tk.BooleanVar()
var_numbers = tk.BooleanVar()
var_symbols = tk.BooleanVar()
var_copy = tk.BooleanVar()

tk.Checkbutton(app, text="Include Letters", variable=var_letters).pack()
tk.Checkbutton(app, text="Include Numbers", variable=var_numbers).pack()
tk.Checkbutton(app, text="Include Symbols", variable=var_symbols).pack()
tk.Checkbutton(app, text="Copy to Clipboard", variable=var_copy).pack()

tk.Button(app, text="Generate Password", command=generate_password).pack(pady=10)

result_entry = tk.Entry(app, width=30)
result_entry.pack()

app.mainloop()
