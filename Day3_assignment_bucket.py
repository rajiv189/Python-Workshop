import tkinter as tk
from tkinter import messagebox

# Function to move selected fruit from bucket to sold bucket
def sell_fruit():
    selected_fruit = bucket_listbox.curselection()
    if not selected_fruit:
        messagebox.showwarning("No Selection", "Please select a fruit to sell.")
        return

    fruit = bucket_listbox.get(selected_fruit)
    bucket_listbox.delete(selected_fruit)
    sold_listbox.insert(tk.END, fruit)

# Function to move selected fruit from sold bucket to bucket
def buy_fruit():
    selected_fruit = sold_listbox.curselection()
    if not selected_fruit:
        messagebox.showwarning("No Selection", "Please select a fruit to buy.")
        return

    fruit = sold_listbox.get(selected_fruit)
    sold_listbox.delete(selected_fruit)
    bucket_listbox.insert(tk.END, fruit)

# Initialize main window
root = tk.Tk()
root.title("Fruit Bucket")

# Create listboxes
bucket_label = tk.Label(root, text="Bucket")
bucket_label.grid(row=0, column=0)

bucket_listbox = tk.Listbox(root, selectmode=tk.SINGLE)
bucket_listbox.grid(row=1, column=0, padx=10, pady=10)

sold_label = tk.Label(root, text="Sold Bucket")
sold_label.grid(row=0, column=2)

sold_listbox = tk.Listbox(root, selectmode=tk.SINGLE)
sold_listbox.grid(row=1, column=2, padx=10, pady=10)

# Add initial fruits to the bucket
fruits = ["Apple", "Banana", "Cherry", "Date", "Elderberry"]
for fruit in fruits:
    bucket_listbox.insert(tk.END, fruit)

# Create buttons
sell_button = tk.Button(root, text="Sell",bg='blue',fg='white', command=sell_fruit)
sell_button.grid(row=1, column=1, padx=10)

buy_button = tk.Button(root, text="Buy",bg='green',fg='white', command=buy_fruit)
buy_button.grid(row=2, column=1, padx=10)

# Start the main event loop
root.mainloop()
