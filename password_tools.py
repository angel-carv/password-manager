import tkinter as tk
from tkinter import ttk, messagebox
import hashlib
import requests
import secrets
import string

# Password Generator Functions
pLength = 15
lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
specials = "!@#$%^&*"
numbers = list(str(i) for i in range(10))
validChars = list(lowercase + uppercase + specials) + numbers

def genPassword():
    return ''.join(secrets.choice(validChars) for _ in range(pLength))

# Password Breach Checker Functions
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

# GUI Functions for Password Checker Tab
def check_password():
    """Handle button click"""
    password = checker_password_entry.get()

    if not password:
        messagebox.showwarning("Empty Field", "Please enter a password!")
        return

    # loading message & set up results label
    checker_result_label.config(text="Checking...", fg="blue")
    window.update()

    # check password
    times_pwned = check_pwned_password(password)

    if times_pwned > 0:
        checker_result_label.config(
            text=f"Password found in {times_pwned:,} breaches!",
            fg="red"
        )
        messagebox.showwarning(
            "Compromised Password",
            f"This password has been found in {times_pwned:,} data breaches.\n\nChoose a different password!"
        )
    else:
        checker_result_label.config(
            text="Password not found in breaches!",
            fg="green"
        )
        messagebox.showinfo(
            "Safe Password",
            "This password has not been found in any known data breaches."
        )

def toggle_password():
    #show/hide password
    if checker_password_entry.cget('show') == '':
        checker_password_entry.config(show='*')
        checker_toggle_btn.config(text="Show")
    else:
        checker_password_entry.config(show='')
        checker_toggle_btn.config(text="Hide")

def clear_checker_fields():
    #clear button logic
    checker_password_entry.delete(0, tk.END)
    checker_result_label.config(text="")

# GUI Functions for Password Generator Tab
def showPassword():
    password = genPassword()
    gen_passwordLabel.config(text=password)
    gen_copiedLabel.config(text="")  # clear old "Copied!" message

def copyToClipboard():
    password = gen_passwordLabel.cget("text")  # get current label text
    if password:
        window.clipboard_clear()
        window.clipboard_append(password)
        gen_copiedLabel.config(text="Copied to clipboard!")
    else:
        gen_copiedLabel.config(text="No password to copy.")

# Main window
window = tk.Tk()
window.title("Password Tools")
window.geometry("600x400")
window.resizable(False, False)

# Create notebook (tab container)
notebook = ttk.Notebook(window)
notebook.pack(fill='both', expand=True, padx=10, pady=10)

# ========== TAB 1: Password Breach Checker ==========
checker_tab = ttk.Frame(notebook)
notebook.add(checker_tab, text="Breach Checker")

checker_title_label = tk.Label(
    checker_tab,
    text="🔒 Password Breach Checker",
    font=("Arial", 18, "bold"),
    pady=20
)
checker_title_label.pack()

# password frame
checker_password_frame = tk.Frame(checker_tab)
checker_password_frame.pack(pady=10)

checker_password_label = tk.Label(
    checker_password_frame,
    text="Enter Password:",
    font=("Arial", 12)
)
checker_password_label.pack(side=tk.LEFT, padx=5)

checker_password_entry = tk.Entry(
    checker_password_frame,
    font=("Arial", 12),
    width=25,
    show="*"
)
checker_password_entry.pack(side=tk.LEFT, padx=5)

checker_toggle_btn = tk.Button(
    checker_password_frame,
    text="Show",
    command=toggle_password,
    width=6
)
checker_toggle_btn.pack(side=tk.LEFT, padx=5)

# check/clear buttons
checker_button_frame = tk.Frame(checker_tab)
checker_button_frame.pack(pady=20)

checker_check_btn = tk.Button(
    checker_button_frame,
    text="Check Password",
    command=check_password,
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    width=15,
    cursor="hand2"
)
checker_check_btn.pack(side=tk.LEFT, padx=10)

checker_clear_btn = tk.Button(
    checker_button_frame,
    text="Clear",
    command=clear_checker_fields,
    font=("Arial", 12),
    bg="#f44336",
    fg="white",
    width=10,
    cursor="hand2"
)
checker_clear_btn.pack(side=tk.LEFT, padx=10)

# result label
checker_result_label = tk.Label(
    checker_tab,
    text="",
    font=("Arial", 12, "bold"),
    pady=10
)
checker_result_label.pack()

# ========== TAB 2: Password Generator ==========
generator_tab = ttk.Frame(notebook)
notebook.add(generator_tab, text="Password Generator")

gen_title_label = tk.Label(
    generator_tab,
    text="🔑 Secure Password Generator",
    font=("Arial", 18, "bold"),
    pady=20
)
gen_title_label.pack()

gen_welcome = tk.Label(generator_tab, text="Generate a secure password", font=("Arial", 12))
gen_welcome.pack(pady=10)

gen_goButton = ttk.Button(generator_tab, text="Generate Password", command=showPassword)
gen_goButton.pack(pady=15)

gen_passwordLabel = tk.Label(generator_tab, text="", font=("Courier", 16), fg="green")
gen_passwordLabel.pack(pady=10)

gen_copyButton = ttk.Button(generator_tab, text="Copy Password", command=copyToClipboard)
gen_copyButton.pack(pady=5)

gen_copiedLabel = tk.Label(generator_tab, text="", font=("Helvetica", 10), fg="blue")
gen_copiedLabel.pack(pady=5)

window.mainloop()
