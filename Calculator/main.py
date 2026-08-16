import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Calculator")
root.geometry("350x500")
root.resizable(False, False)
root.configure(bg="#2c3e50")

# Entry field
entry = tk.Entry(
    root,
    font=("Arial", 24),
    bd=10,
    relief="ridge",
    justify="right"
)
entry.pack(fill="both", padx=10, pady=15, ipady=10)

# Functions
def press(key):
    entry.insert(tk.END, key)

def clear():
    entry.delete(0, tk.END)

def backspace():
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current[:-1])

def equal():
    try:
        result = str(eval(entry.get()))
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Button layout
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "+", "="],
    ["C", "←"]
]

for row in buttons:
    frame = tk.Frame(root, bg="#2c3e50")
    frame.pack(expand=True, fill="both")

    for btn in row:

        if btn == "=":
            command = equal
            bg = "#27ae60"

        elif btn == "C":
            command = clear
            bg = "#e74c3c"

        elif btn == "←":
            command = backspace
            bg = "#f39c12"

        else:
            command = lambda x=btn: press(x)
            bg = "#34495e"

        tk.Button(
            frame,
            text=btn,
            command=command,
            font=("Arial", 18, "bold"),
            bg=bg,
            fg="white",
            activebackground="#5d6d7e",
            activeforeground="white",
            relief="raised",
            bd=3
        ).pack(side="left", expand=True, fill="both", padx=5, pady=5)

root.mainloop()