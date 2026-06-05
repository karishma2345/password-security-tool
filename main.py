import tkinter as tk
from tkinter import messagebox
import re
import hashlib

# -------- Password Strength Checker --------
def check_strength():
    password = entry.get()
    strength = 0

    if len(password) >= 8:
        strength += 1
    if re.search("[a-z]", password):
        strength += 1
    if re.search("[A-Z]", password):
        strength += 1
    if re.search("[0-9]", password):
        strength += 1
    if re.search("[@#$%^&+=]", password):
        strength += 1

    if strength <= 2:
        result.set("Weak ❌")
    elif strength <= 4:
        result.set("Medium ⚠️")
    else:
        result.set("Strong ✅")

# -------- Hash Password --------
def hash_password():
    password = entry.get()
    if password == "":
        messagebox.showwarning("Warning", "Enter a password first!")
        return

    hashed = hashlib.sha256(password.encode()).hexdigest()
    result.set(f"Hash:\n{hashed}")

# -------- Crack Password --------
def crack_password():
    target_hash = entry.get()

    if target_hash == "":
        messagebox.showwarning("Warning", "Enter hash to crack!")
        return

    try:
        with open("wordlist.txt", "r") as file:
            for line in file:
                word = line.strip()
                hashed_word = hashlib.sha256(word.encode()).hexdigest()

                if hashed_word == target_hash:
                    result.set(f"Password Found: {word} ✅")
                    return

        result.set("Password not found ❌")

    except FileNotFoundError:
        messagebox.showerror("Error", "wordlist.txt not found!")

# -------- Clear Input --------
def clear_text():
    entry.delete(0, tk.END)
    result.set("")

# -------- GUI Setup --------
root = tk.Tk()
root.title("🔐 Password Security Tool")
root.geometry("420x350")
root.configure(bg="#1e1e1e")

# Title
tk.Label(root, text="Password Security Tool", 
         font=("Arial", 16, "bold"), 
         fg="white", bg="#1e1e1e").pack(pady=10)

# Input
tk.Label(root, text="Enter Password / Hash:", 
         fg="white", bg="#1e1e1e").pack()

entry = tk.Entry(root, width=35)
entry.pack(pady=8)

# Buttons
tk.Button(root, text="Check Strength", command=check_strength, width=20).pack(pady=4)
tk.Button(root, text="Hash Password", command=hash_password, width=20).pack(pady=4)
tk.Button(root, text="Crack Password", command=crack_password, width=20).pack(pady=4)
tk.Button(root, text="Clear", command=clear_text, width=20).pack(pady=4)

# Result
result = tk.StringVar()
tk.Label(root, textvariable=result, wraplength=380, 
         fg="lightgreen", bg="#1e1e1e").pack(pady=15)

root.mainloop()