import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("School Management System")
root.geometry("520x400")

students = []

tk.Label(root, text="Student Admission Portal", font=("Arial", 14, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=5)

tk.Label(frame, text="Name:").grid(row=0, column=0, padx=5, pady=5)
name_entry = tk.Entry(frame, width=25)
name_entry.grid(row=0, column=1)

tk.Label(frame, text="Roll No:").grid(row=1, column=0, padx=5, pady=5)
roll_entry = tk.Entry(frame, width=25)
roll_entry.grid(row=1, column=1)

tk.Label(frame, text="Class/Sec:").grid(row=2, column=0, padx=5, pady=5)
cls_entry = tk.Entry(frame, width=25)
cls_entry.grid(row=2, column=1)

listbox = tk.Listbox(root, width=55, height=10)
listbox.pack(pady=10)

def add_student():
    n = name_entry.get().strip()
    r = roll_entry.get().strip()
    c = cls_entry.get().strip()
    if not n or not r:
        messagebox.showwarning("Error", "enter name and roll no")
        return
    rec = f"{r} | {n} | Class: {c}"
    students.append(rec)
    listbox.insert(tk.END, rec)
    name_entry.delete(0, tk.END)
    roll_entry.delete(0, tk.END)
    cls_entry.delete(0, tk.END)

tk.Button(root, text="Add Student", command=add_student, bg="#2e7d32", fg="white").pack()

if __name__ == "__main__":
    root.mainloop()

def delete_selected():
    sel = listbox.curselection()
    if sel:
        listbox.delete(sel[0])

tk.Button(root, text="Remove Selected", command=delete_selected).pack(pady=4)
