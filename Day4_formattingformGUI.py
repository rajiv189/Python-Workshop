#using grid in the place of 'pack' because grid include pad,row,column index
import tkinter as tk
from tkinter import messagebox
win= tk.Tk()
win.title('Login form')
win.geometry('300x300')

def login():
    un=textbox_UN.get()
    pw=textbox_PASS.get()
    if un=='Rajiv' and pw=='1234':
     messagebox.showinfo('Login success','Welcome Thank you!')
    else:
        messagebox.showerror('Login failed','invalid username or password')

label_UN=tk.Label(win,text='USERNAME')
label_UN.grid(row=0,column=0,padx=20,pady=10)

textbox_UN=tk.Entry(win)
textbox_UN.grid(row=0,column=1,padx=20,pady=10)


label_PASS=tk.Label(win,text='PASSWORD')
label_PASS.grid(row=1,column=0,padx=20,pady=10)

textbox_PASS=tk.Entry(win,show='*')
textbox_PASS.grid(row=1, column=1, padx=20,pady=10)


# def change_color():
#    colorVal=radio_var.get()
#    if colorVal==1:
#       win.config(bg='blue')

#       if colorVal==2:
#          win.config(bg='red')

#          radio_var=tk.IntVar()
#          radioBtn=tk.Radiobutton(win,text='blue',variable=radio_var,value=1,command=change_color)
#          radioBtn.grid(row=4,column=1,padx=20,pady=20)

         



# btn_login=tk.Button(win,text='LOGIN',bg='blue',fg='white',command=login)
# btn_login.grid(row=2,column=1,padx=10,pady=20)

 win.mainloop()