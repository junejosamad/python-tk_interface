import tkinter as tk

# Create the main application window
root = tk.Tk()
root.title("HR Notice Window")
root.geometry("700x400")

# Configure rows and columns to expand with the window
for i in range(2):
    root.rowconfigure(i, weight=1)
    root.columnconfigure(i, weight=1)

notice_text = "Welcome to Employee Registration\nand Salary Utility System"

# Create labels with different background colors for visibility
label_n = tk.Label(root, text=notice_text, bg="lightblue", width=35, height=5)
label_e = tk.Label(root, text=notice_text, bg="lightgreen", width=35, height=5)
label_s = tk.Label(root, text=notice_text, bg="lightyellow", width=35, height=5)
label_w = tk.Label(root, text=notice_text, bg="lightpink", width=35, height=5)

# Place labels demonstrating sticky positions (North, East, South, West)
label_n.grid(row=0, column=0, padx=10, pady=10, sticky="n")
label_e.grid(row=0, column=1, padx=10, pady=10, sticky="e")
label_s.grid(row=1, column=0, padx=10, pady=10, sticky="s")
label_w.grid(row=1, column=1, padx=10, pady=10, sticky="w")

# Run the application
root.mainloop()