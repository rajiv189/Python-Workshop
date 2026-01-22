# import tkinter as tk
# win=tk.Tk()
# win.geometry('300x300')
# win.title('increment_decrement_APP')
# class increment_decrement:
#     def __init__(self,Increment,Decrement):
#         self.Decrement=Decrement
#         self.Increment=Increment


#         def Increment(self,value,Increment_Button):
#             Increment_Button=tk.Button(win,text='+',bg='blue',fg='white')
#             Increment_Button.grid(row=3,column=0,padx=20,pady=20)
#             Increment_Button += self.value



#         def Decrement(self,value,Decrement_Button):
#             Decrement_Button=tk.Button(win,text='-',bg='blue',fg='white')
#             Increment_Button.grid(row=3,column=1,padx=20,pady=20)
#             Increment_Button -= self.value

#win.mainloop()







# import tkinter as tk

# class CounterApp:
#     def __init__(self,win):
#         self.win=win
#         self.win.title('Counter App')
#         self.win.geometry('500x500')

#         self.counter=0

#         self.label=tk.Label(win,text=f'counter:{self.counter}')
#         self.label.pack(pady=20)


#         self.increment_btn=tk.Button(win,text='+',bg='blue',fg='white',command=self.Increment)
#         self.increment_btn.grid(row=1,column=0,padx=20,pady=20)

#         self.Decrenent_btn=tk.Button(win,text='-',bg='blue',fg='white',command=self.Decrement)
#         self.Decrement_btn.grid(row=1,column=1,padx=20,pady=20)

#     def Increment(self):
#             self.counter+=1
#             self.label.config(text=f'Counter: {self.counter}')


#     def Decrement(self):
#             self.counter-=1
#             self.label.config(text=f'Counter: {self.counter}')
        
        






# window=tk.Tk()
# app=CounterApp(window)


# window.mainloop()




import tkinter as tk

class CounterApp:
    def __init__(self, win):
        self.win = win
        self.win.title('Counter App')
        self.win.geometry('500x500')

        self.counter = 0

        self.label = tk.Label(win, text=f'Counter: {self.counter}')
        self.label.pack(pady=20)

        self.increment_btn = tk.Button(win, text='+', bg='blue', fg='white', command=self.increment)
        self.increment_btn.pack(side=tk.LEFT, padx=20, pady=20)

        self.decrement_btn = tk.Button(win, text='-', bg='blue', fg='white', command=self.decrement)
        self.decrement_btn.pack(side=tk.LEFT, padx=20, pady=20)

    def increment(self):
        self.counter += 1
        self.label.config(text=f'Counter: {self.counter}')

    def decrement(self):
        self.counter -= 1
        self.label.config(text=f'Counter: {self.counter}')

window = tk.Tk()
app = CounterApp(window)
window.mainloop()
