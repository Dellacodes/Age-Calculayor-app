import tkinter as tk
from tkinter import messagebox
from datetime import datetime

def calculate_age():
    try:
        # Get values from entry fields
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())
        
        # Get current date
        today = datetime.now()
        
        # Calculate age
        age = today.year - year
        
        # Check if birthday has occurred this year
        if today.month < month or (today.month == month and today.day < day):
            age -= 1
            
        result_label.config(text=f"Your age is: {age} years")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")

# Create main window
root = tk.Tk()
root.title("Age Calculator")
root.geometry("300x200")

# Create and place widgets
tk.Label(root, text="Enter your date of birth:").pack(pady=5)

# Frame for date inputs
date_frame = tk.Frame(root)
date_frame.pack(pady=5)

tk.Label(date_frame, text="Day:").grid(row=0, column=0)
day_entry = tk.Entry(date_frame, width=5)
day_entry.grid(row=0, column=1)

tk.Label(date_frame, text="Month:").grid(row=0, column=2)
month_entry = tk.Entry(date_frame, width=5)
month_entry.grid(row=0, column=3)

tk.Label(date_frame, text="Year:").grid(row=0, column=4)
year_entry = tk.Entry(date_frame, width=8)
year_entry.grid(row=0, column=5)

# Calculate button
calculate_button = tk.Button(root, text="Calculate Age", command=calculate_age)
calculate_button.pack(pady=10)

# Result label
result_label = tk.Label(root, text="")
result_label.pack(pady=10)

# Start the application
root.mainloop()