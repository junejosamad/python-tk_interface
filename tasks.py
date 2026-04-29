import tkinter as tk
from tkinter import messagebox
import re

def validate_and_submit():
    """Validates registration inputs and submits the form."""
    f_name = entry_fname.get().strip()
    l_name = entry_lname.get().strip()
    email = entry_email.get().strip()
    dept = entry_dept.get().strip()

    # 1. Check if fields are empty
    if not f_name or not l_name or not email or not dept:
        messagebox.showwarning("Validation Error", "All registration fields must be filled.")
        return

    # 2. Check if names contain numeric values
    if any(char.isdigit() for char in f_name) or any(char.isdigit() for char in l_name):
        messagebox.showwarning("Validation Error", "Names cannot contain numeric values.")
        return

    # 3. Check for valid email format using regex
    email_pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    if not re.match(email_pattern, email):
        messagebox.showwarning("Validation Error", "Please enter a valid email address.")
        return

    # Successful Submission
    messagebox.showinfo("Success", f"Employee {f_name} {l_name} registered successfully in {dept}!")

def calculate_salary():
    """Calculates the salary based on daily wage and working days."""
    try:
        wage = float(entry_wage.get())
        days = float(entry_days.get())
        
        if wage < 0 or days < 0:
            messagebox.showwarning("Logic Error", "Wage and days cannot be negative.")
            return
            
        total_salary = wage * days
        result_var.set(f"Total Salary: ${total_salary:,.2f}")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values for the calculator.")

def clear_form():
    """Clears all input fields and resets the result label."""
    entry_fname.delete(0, tk.END)
    entry_lname.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_dept.delete(0, tk.END)
    entry_wage.delete(0, tk.END)
    entry_days.delete(0, tk.END)
    result_var.set("Total Salary: $0.00")

# --- GUI Setup ---
root = tk.Tk()
root.title("Employee Registration & Salary Utility System")
root.geometry("450x550")
root.resizable(False, False)

# Section 1: Employee Registration (Tasks 3 & 4)
tk.Label(root, text="--- Employee Registration ---", font=("Arial", 12, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(root, text="First Name:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
entry_fname = tk.Entry(root, width=30)
entry_fname.grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Last Name:").grid(row=2, column=0, padx=10, pady=5, sticky="w")
entry_lname = tk.Entry(root, width=30)
entry_lname.grid(row=2, column=1, padx=10, pady=5)

tk.Label(root, text="Email Address:").grid(row=3, column=0, padx=10, pady=5, sticky="w")
entry_email = tk.Entry(root, width=30)
entry_email.grid(row=3, column=1, padx=10, pady=5)

tk.Label(root, text="Department:").grid(row=4, column=0, padx=10, pady=5, sticky="w")
entry_dept = tk.Entry(root, width=30)
entry_dept.grid(row=4, column=1, padx=10, pady=5)

btn_submit = tk.Button(root, text="Submit Registration", command=validate_and_submit, bg="lightblue", width=20)
btn_submit.grid(row=5, column=0, columnspan=2, pady=15)

# Section 2: Salary Utility Calculator (Task 5)
tk.Label(root, text="--- Salary Utility Calculator ---", font=("Arial", 12, "bold")).grid(row=6, column=0, columnspan=2, pady=10)

tk.Label(root, text="Daily Wage ($):").grid(row=7, column=0, padx=10, pady=5, sticky="w")
entry_wage = tk.Entry(root, width=30)
entry_wage.grid(row=7, column=1, padx=10, pady=5)

tk.Label(root, text="Working Days:").grid(row=8, column=0, padx=10, pady=5, sticky="w")
entry_days = tk.Entry(root, width=30)
entry_days.grid(row=8, column=1, padx=10, pady=5)

btn_calculate = tk.Button(root, text="Calculate Salary", command=calculate_salary, bg="lightgreen", width=20)
btn_calculate.grid(row=9, column=0, columnspan=2, pady=15)

result_var = tk.StringVar()
result_var.set("Total Salary: $0.00")
label_result = tk.Label(root, textvariable=result_var, font=("Arial", 11, "bold"), fg="blue")
label_result.grid(row=10, column=0, columnspan=2, pady=5)

# Section 3: Extra Professional Features (Task 6 - Clear and Exit)
frame_actions = tk.Frame(root)
frame_actions.grid(row=11, column=0, columnspan=2, pady=20)

btn_clear = tk.Button(frame_actions, text="Clear All", command=clear_form, width=12)
btn_clear.grid(row=0, column=0, padx=10)

btn_exit = tk.Button(frame_actions, text="Exit System", command=root.destroy, bg="salmon", width=12)
btn_exit.grid(row=0, column=1, padx=10)

# Run the application
root.mainloop()