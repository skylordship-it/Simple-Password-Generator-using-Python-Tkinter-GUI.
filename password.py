
import tkinter as tk
import random
import string

def generate():
    length = entry.get()

    if not length.isdigit() or int(length) <= 0:
        result.delete(0, tk.END)
        result.insert(0, "Enter a valid length")
        return

    length = int(length)

    chars = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(length):
        password += random.choice(chars)

    result.delete(0, tk.END)
    result.insert(0, password)


root = tk.Tk()
root.title("Password Generator")
root.geometry("350x250")

label = tk.Label(root, text="Password Generator",
                 font=("Arial", 16))
label.pack(pady=15)

tk.Label(root, text="Enter Password Length").pack()

entry = tk.Entry(root)
entry.pack(pady=5)

button = tk.Button(root, text="Generate Password",
                   command=generate)
button.pack(pady=10)

result = tk.Entry(root, width=35)
result.pack(pady=10)

root.mainloop()
