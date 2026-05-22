import tkinter as tk
from tkinter import messagebox


# Validating errors when entering data
def register():
    name=entry_name.get().strip()
    if not name.replace(' ', '').isalpha() or len(name)<8:
        messagebox.showerror("ERROR", "INCOMPLETE NAME. PLEASE ENTER YOUR FULL NAME!")
        return
    email=entry_email.get()
    password=entry_password.get()
    confirm_password=entry_confirm_password.get()

    if not name or not email or not password or not confirm_password:
        messagebox.showerror("ERROR", "FILL IN ALL THE FIELDS!")
        return
    if password != confirm_password:
        messagebox.showerror("ERROR", "PASSWORDS DO NOT MATCH!")
        return
    if '@' not in email or '.' not in email:
        messagebox.showerror("ERROR", "INCOMPLETE EMAIL!")
        return


# Window Create
window=tk.Tk()
window.title('REGISTRATION SCREEN')
window.geometry('500x500')

# Ask for a name
tk.Label(window, text='Full name').pack()
entry_name=tk.Entry(window)
entry_name.pack()

# Ask for email
tk.Label(window, text='Email').pack()
entry_email=tk.Entry(window)
entry_email.pack()

# Ask for password
tk.Label(window, text='Password').pack()
entry_password=tk.Entry(window, show='*')
entry_password.pack()

# Confirm password
tk.Label(window, text='Confirm Password').pack()
entry_confirm_password=tk.Entry(window, show='*')
entry_confirm_password.pack()


# Register button
tk.Button(window, text='REGISTER', command=register).pack()


window.mainloop()