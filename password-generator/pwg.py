import tkinter as tk
from tkinter import messagebox
import string
import random

# Function to generate password
def generate_password():
    try:
        length = int(length_entry.get())
        if length <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid password length (positive integer).")
        return

    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    password_var.set(password)

# Function to copy password to clipboard
def copy_to_clipboard():
    root.clipboard_clear()
    root.clipboard_append(password_var.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

# GUI setup
root = tk.Tk()
root.title("🔐 Stylish Password Generator")
root.geometry("450x300")
root.config(bg="#2c3e50")

# Title label
title = tk.Label(root, text="Password Generator", font=("Helvetica", 20, "bold"), bg="#2c3e50", fg="#ecf0f1")
title.pack(pady=15)

# Password length input
tk.Label(root, text="Enter Password Length:", font=("Helvetica", 12), bg="#2c3e50", fg="#ecf0f1").pack(pady=5)
length_entry = tk.Entry(root, font=("Helvetica", 12), justify="center")
length_entry.pack(pady=5)

# Generate button
generate_btn = tk.Button(root, text="Generate Password", command=generate_password, font=("Helvetica", 12), bg="#27ae60", fg="white", padx=10, pady=5)
generate_btn.pack(pady=10)

# Display generated password
password_var = tk.StringVar()
password_label = tk.Entry(root, textvariable=password_var, font=("Courier", 14, "bold"), justify="center", bd=0, bg="#ecf0f1", fg="#2c3e50")
password_label.pack(pady=10, ipady=5)

# Copy button
copy_btn = tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard, font=("Helvetica", 12), bg="#2980b9", fg="white", padx=10, pady=5)
copy_btn.pack(pady=10)

root.mainloop()
