from app import percentage_to_cash, get_allocation

def calculate_allocaation():
    age = int(age_entry.get())
    total_investable_amount = float(total_investable_amount_entry.get())
    equity, large_cap, mid_cap, small_cap, debt, gold = get_allocation(age)

    result = f"""Investment Allocation for ₹{total_investable_amount}

Recommended Asset Allocation:
Equity : ₹{percentage_to_cash(total_investable_amount, equity)}
    Large Cap : ₹{percentage_to_cash(total_investable_amount, large_cap)}
    Mid Cap : ₹{percentage_to_cash(total_investable_amount, mid_cap)}
    Small Cap : ₹{percentage_to_cash(total_investable_amount, small_cap)}
Debt : ₹{percentage_to_cash(total_investable_amount, debt)}
Gold / Alternatives : ₹{percentage_to_cash(total_investable_amount, gold)}"""

    result_label.config(text = result)
    
# Create a tkinter app

import tkinter as tk

root = tk.Tk()
root.title("Stock Market Investment Tool")
root.geometry("500x400")

label = tk.Label(root, text = "Investment Details", font = ("arial", 14, "bold"))
label.pack(pady = 10)

frame = tk.Frame(root)
frame.pack()

# Fetch age from user

age_label = tk.Label(frame, text = "Your Age")
age_label.grid(row = 0, column = 0, pady = 5, sticky = "w")

age_entry = tk.Entry(frame)
age_entry.grid(row = 0, column = 1, pady = 5)

# Fetch investable amount from user

total_investable_amount_label = tk.Label(frame, text = "Investment Amount")
total_investable_amount_label.grid(row = 1, column = 0, pady = 5, sticky = "w")

total_investable_amount_entry = tk.Entry(frame)
total_investable_amount_entry.grid(row = 1, column = 1, pady = 5)

# Button to calculate asset allocation

button = tk.Button(root, text = "Calculate Investment Allocation", command = calculate_allocaation)
button.pack(pady = 15)

# Display asset allocation

result_label = tk.Label(root, text = "", justify = "left", font = ("courier new", 10))
result_label.pack()

root.mainloop()
