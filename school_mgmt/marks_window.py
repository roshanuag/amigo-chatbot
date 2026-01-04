import tkinter as tk
from tkinter import messagebox

def open_marks_calc():
    win = tk.Toplevel()
    win.title("Result Calculator")
    win.geometry("350x300")

    subjects = ["Physics", "Chemistry", "Maths", "English", "CS"]
    entries = []

    for i, sub in enumerate(subjects):
        tk.Label(win, text=sub).grid(row=i, column=0, padx=10, pady=5)
        e = tk.Entry(win, width=12)
        e.grid(row=i, column=1)
        entries.append(e)

    res_lbl = tk.Label(win, text="Percentage: --", font=("Arial", 11, "bold"))
    res_lbl.grid(row=6, column=0, columnspan=2, pady=10)

    def calc():
        try:
            vals = [float(e.get()) for e in entries]
            pct = sum(vals) / len(vals)
            grade = "A" if pct >= 85 else ("B" if pct >= 70 else ("C" if pct >= 50 else "F"))
            res_lbl.config(text=f"Percentage: {pct:.2f}% (Grade {grade})")
        except ValueError:
            messagebox.showerror("Invalid", "enter numbers only")

    tk.Button(win, text="Calculate", command=calc).grid(row=5, column=0, columnspan=2, pady=8)
