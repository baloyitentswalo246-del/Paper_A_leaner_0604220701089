import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime

def save_data():
    try:
        learner_id = entry_id.get()
        learner_name = entry_name.get()
        programme = entry_programme.get()
        quiz_mark = int(entry_quiz.get())
        learner_type = entry_type.get()
        reg_date = entry_date.get()

        datetime.strptime(reg_date, "%Y-%m-%d") 

        messagebox.showinfo("Saved", "Learner data saved successfully!")
    except ValueError:
        messagebox.showerror("Error", "Please check numeric fields and date format (YYYY-MM-DD).")

def clear_fields():
    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_programme.set("")
    entry_quiz.delete(0, tk.END)
    entry_type.set("")
    entry_date.delete(0, tk.END)

root = tk.Tk()
root.title("Learner Information System")
root.geometry("450x350")

tk.Label(root, text="Learner ID").grid(row=0, column=0, padx=10, pady=5)
entry_id = tk.Entry(root)
entry_id.grid(row=0, column=1)

tk.Label(root, text="Learner Name").grid(row=1, column=0, padx=10, pady=5)
entry_name = tk.Entry(root)
entry_name.grid(row=1, column=1)

tk.Label(root, text="Programme").grid(row=2, column=0, padx=10, pady=5)
entry_programme = ttk.Combobox(root, values=["Data", "Python", "Cloud"])
entry_programme.grid(row=2, column=1)

tk.Label(root, text="Quiz Mark").grid(row=3, column=0, padx=10, pady=5)
entry_quiz = tk.Entry(root)
entry_quiz.grid(row=3, column=1)

tk.Label(root, text="Learner Type").grid(row=4, column=0, padx=10, pady=5)
entry_type = ttk.Combobox(root, values=["Funded", "Standard"])
entry_type.grid(row=4, column=1)

tk.Label(root, text="Registration Date (YYYY-MM-DD)").grid(row=5, column=0, padx=10, pady=5)
entry_date = tk.Entry(root)
entry_date.grid(row=5, column=1)

tk.Button(root, text="Save", command=save_data).grid(row=6, column=0, pady=20)
tk.Button(root, text="Clear", command=clear_fields).grid(row=6, column=1)
tk.Button(root, text="Exit", command=root.quit).grid(row=6, column=2)

root.mainloop()