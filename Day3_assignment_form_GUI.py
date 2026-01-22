import tkinter as tk
win= tk.Tk()
win.title('Login form')
win.geometry('300x300')

def login():
    un=textbox_UN.get()
    if un=='Gargi':
     print('Logged successfully')
    else:
        print('incorrect username')

label_UN=tk.Label(win,text='USERNAME')
label_UN.pack()
textbox_UN=tk.Entry(win)
textbox_UN.pack()
label_PASS=tk.Label(win,text='PASSWORD')
label_PASS.pack()
textbox_PASS=tk.Entry(win,show='*')
textbox_PASS.pack()
btn_login=tk.Button(win,text='LOGIN',bg='blue',fg='white',command=login)
btn_login.pack()


win.mainloop()