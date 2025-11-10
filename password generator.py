import tkinter as tk
from tkinter import messagebox, scrolledtext
import random
import string
import os
# -----------------------------------------
# FUNCTION TO GENERATE PASSWORD
# -----------------------------------------
def generate_password():
    length = length_entry.get()
    if not length.isdigit() or int(length) < 4:
        messagebox.showwarning("Invalid", "Please enter a valid length (min 4).")
        return
    length = int(length)
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)


# -----------------------------------------
# FUNCTION TO SAVE PASSWORD
# -----------------------------------------
def save_password():
    website = website_entry.get().strip()
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    if not website or not username or not password:
        messagebox.showwarning("Missing Info", "Please fill all fields before saving.")
        return

    with open("passwords.txt", "a") as file:
        file.write(f"{website} | {username} | {password}\n")

    messagebox.showinfo("Saved", f"Password saved for {website}!")
    website_entry.delete(0, tk.END)
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)


# -----------------------------------------
# FUNCTION TO VIEW SAVED PASSWORDS
# -----------------------------------------
def view_passwords():
    if not os.path.exists("passwords.txt"):
        messagebox.showinfo("No Data", "No saved passwords found.")
        return

    with open("passwords.txt", "r") as file:
        data = file.read()

    view_window = tk.Toplevel(root)
    view_window.title("Saved Passwords")
    view_window.geometry("450x300")
    text_area = scrolledtext.ScrolledText(view_window, wrap=tk.WORD, font=("Consolas", 10))
    text_area.pack(fill="both", expand=True, padx=10, pady=10)
    text_area.insert(tk.END, data)
    text_area.config(state='disabled')


# -----------------------------------------
# GUI SETUP
# -----------------------------------------
root = tk.Tk()
root.title("🔐 Password Generator & Manager")
root.geometry("500x450")
root.config(bg="#f0f0f0")

title_label = tk.Label(root, text="🔑 Password Generator & Manager", font=("Arial", 18, "bold"), fg="blue", bg="#f0f0f0")
title_label.pack(pady=20)

# Website
tk.Label(root, text="Website / App:", font=("Arial", 12), bg="#f0f0f0").pack()
website_entry = tk.Entry(root, width=40, font=("Arial", 12))
website_entry.pack(pady=5)

# Username
tk.Label(root, text="Username / Email:", font=("Arial", 12), bg="#f0f0f0").pack()
username_entry = tk.Entry(root, width=40, font=("Arial", 12))
username_entry.pack(pady=5)

# Password
tk.Label(root, text="Generated Password:", font=("Arial", 12), bg="#f0f0f0").pack()
password_entry = tk.Entry(root, width=40, font=("Arial", 12))
password_entry.pack(pady=5)

# Length input
tk.Label(root, text="Password Length:", font=("Arial", 12), bg="#f0f0f0").pack()
length_entry = tk.Entry(root, width=10, font=("Arial", 12))
length_entry.insert(0, "12")
length_entry.pack(pady=5)

# Buttons
generate_btn = tk.Button(root, text="Generate Password", command=generate_password, bg="green", fg="white", font=("Arial", 12, "bold"))
generate_btn.pack(pady=10)

save_btn = tk.Button(root, text="Save Password", command=save_password, bg="blue", fg="white", font=("Arial", 12, "bold"))
save_btn.pack(pady=5)

view_btn = tk.Button(root, text="View Saved Passwords", command=view_passwords, bg="gray", fg="white", font=("Arial", 12, "bold"))
view_btn.pack(pady=5)

root.mainloop()
