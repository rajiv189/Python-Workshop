import tkinter as tk
from tkinter import messagebox

class LoginForm:
    def __init__(self, win):
        self.win = win
        self.win.title('Login Form')
        self.win.geometry('300x200')

        # Username label and entry
        self.username_label = tk.Label(win, text="Username:")
        self.username_label.pack(pady=5)
        self.username_entry = tk.Entry(win)
        self.username_entry.pack(pady=5)

        # Password label and entry
        self.password_label = tk.Label(win, text="Password:")
        self.password_label.pack(pady=5)
        self.password_entry = tk.Entry(win, show="*")
        self.password_entry.pack(pady=5)

        # Login button
        self.login_button = tk.Button(win, text="Login",bg='blue',fg='white', command=self.check_login)
        self.login_button.pack(pady=20)

    def check_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        
        if username == "Rajiv" and password == "12345":
            messagebox.showinfo("Login Successful", "Welcome Rajiv!")
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")


window = tk.Tk()
app = LoginForm(window)


window.mainloop()
