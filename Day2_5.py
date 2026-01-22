# Learning tkinter
import tkinter as tk

win= tk.Tk()

win.geometry('500x500')
win.title('Rajiv App')
button1=tk.Button(win,text='close',width=20,command=win.destroy)
button1.pack(padx=50,pady=250)
win.mainloop()