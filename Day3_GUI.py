# simple Login form
import tkinter as tk
win= tk.Tk()
win.title('LOGIN FORM')
def login():
    un= textbox_UN.get()
    if un=='Rajiv':
        print('Logged in')
    else:
        print('incorrect username')
      


win.geometry('250x250')
label_UN=tk.Label(win,text='USERNAME')
label_UN.pack()
textbox_UN=tk.Entry(win)
textbox_UN.pack()
label_PASS=tk.Label(win,text='PASSWORD')
label_PASS.pack()
textbox_PASS=tk.Entry(win,show='*')
textbox_PASS.pack()
btnlogin=tk.Button(win,text='LOGIN',bg='blue',fg='white',command=login)
btnlogin.pack()
win.mainloop()