import tkinter as tk
from tkinter import messagebox
import hashlib
import requests

def check_pwned_password(password):
    #check sha1 hash from HIBP db
    #string to byte to sha1 obj to hexa string then capitialized to match HIBP db
    sha1_password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix = sha1_password[:5]
    suffix = sha1_password[5:]
    

    #returns list of hashes with the prefix
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    response = requests.get(url)
    
    hashes = response.text.splitlines()
    for line in hashes:
        hash_suffix, count = line.split(':')
        if hash_suffix == suffix:
            return int(count)
    return 0

def check_password():
    """Handle button click"""
    password = password_entry.get()
    
    if not password:
        messagebox.showwarning("Empty Field", "Please enter a password!")
        return
    
    # loading message & set up results label
    result_label.config(text="Checking...", fg="blue")
    window.update()
    
    # check password
    times_pwned = check_pwned_password(password)
    
    if times_pwned > 0:
        result_label.config(
            text=f"Password found in {times_pwned:,} breaches!",
            fg="red"
        )
        messagebox.showwarning(
            "Compromised Password",
            f"This password has been found in {times_pwned:,} data breaches.\n\nChoose a different password!"
        )
    else:
        result_label.config(
            text="Password not found in breaches!",
            fg="green"
        )
        messagebox.showinfo(
            "Safe Password",
            "This password has not been found in any known data breaches."
        )

def toggle_password():
    #show/hide password
    if password_entry.cget('show') == '':
        password_entry.config(show='*')
        toggle_btn.config(text="Show")
    else:
        password_entry.config(show='')
        toggle_btn.config(text="Hide")

def clear_fields():
    #clear button logic
    password_entry.delete(0, tk.END)
    result_label.config(text="")

# tkinter main window
window = tk.Tk()
window.title("Password Breach Checker")
window.geometry("500x300")
window.resizable(False, False)

title_label = tk.Label(
    window,
    text="🔒 Password Breach Checker",
    font=("Arial", 18, "bold"),
    pady=20
)
title_label.pack()

# password frame
password_frame = tk.Frame(window)
password_frame.pack(pady=10)

password_label = tk.Label(
    password_frame,
    text="Enter Password:",
    font=("Arial", 12)
)
password_label.pack(side=tk.LEFT, padx=5)

password_entry = tk.Entry(
    password_frame,
    font=("Arial", 12),
    width=25,
    show="*"
)
password_entry.pack(side=tk.LEFT, padx=5)

toggle_btn = tk.Button(
    password_frame,
    text="Show",
    command=toggle_password,
    width=6
)
toggle_btn.pack(side=tk.LEFT, padx=5)

# check/clear buttons
button_frame = tk.Frame(window)
button_frame.pack(pady=20)

check_btn = tk.Button(
    button_frame,
    text="Check Password",
    command=check_password,
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    width=15,
    cursor="hand2"
)
check_btn.pack(side=tk.LEFT, padx=10)

clear_btn = tk.Button(
    button_frame,
    text="Clear",
    command=clear_fields,
    font=("Arial", 12),
    bg="#f44336",
    fg="white",
    width=10,
    cursor="hand2"
)
clear_btn.pack(side=tk.LEFT, padx=10)

# result label
result_label = tk.Label(
    window,
    text="",
    font=("Arial", 12, "bold"),
    pady=10
)
result_label.pack()

window.mainloop()