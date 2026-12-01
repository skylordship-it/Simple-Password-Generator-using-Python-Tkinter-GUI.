
import tkinter as tk
import string

def check_password():
    password = entry.get()

    if (len(password) >= 8 and
        any(c.isupper() for c in password) and
        any(c.islower() for c in password) and
        any(c.isdigit() for c in password) and
        any(c in string.punctuation for c in password)):
        result.config(text="Strong Password: YES", fg="green")

    else:
        result.config(text="Strong Password: NO", fg="red")


root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("350x250")

tk.Label(root, text="Password Strength Checker",
         font=("Arial", 15, "bold")).pack(pady=15)

tk.Label(root, text="Enter Your Password").pack()

entry = tk.Entry(root, width=30, show="*")
entry.pack(pady=10)

tk.Button(root, text="Check Password",
          command=check_password).pack(pady=10)

result = tk.Label(root, text="")
result.pack(pady=10)

root.mainloop()
