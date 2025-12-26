import tkinter as tk

def login():
    username = username_entry.get()
    password = password_entry.get()
    if username == "admin" and password == "1234":
        result_label.config(text="Login Successful!", fg="green")
        print("login successful")
    else:
        result_label.config(text="Invalid Credentials", fg="red")
        print("login failed")

root = tk.Tk()
root.title("Login Form")
root.geometry("500x300")

tk.Label(root, text="Username:").pack()
username_entry = tk.Entry(root)
username_entry.pack()

tk.Label(root, text="Password:").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack()

login_button = tk.Button(root, text="Login", command=login)
login_button.pack()

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()
