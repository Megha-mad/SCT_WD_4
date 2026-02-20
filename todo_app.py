import tkinter as tk
from tkinter import messagebox

tasks = []

def add_task():
    task = task_entry.get().strip()
    date = date_entry.get().strip()
    time = time_entry.get().strip()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task!")
        return

    task_data = f"{task}|{date}|{time}"
    tasks.append(task_data)
    listbox.insert(tk.END, f"{task} | {date} {time}")

    task_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)
    time_entry.delete(0, tk.END)

def delete_task():
    try:
        index = listbox.curselection()[0]
        listbox.delete(index)
        tasks.pop(index)
    except:
        messagebox.showwarning("Warning", "Select a task to delete!")

def mark_complete():
    try:
        index = listbox.curselection()[0]
        text = listbox.get(index)
        if not text.startswith("✔"):
            listbox.delete(index)
            listbox.insert(index, "✔ " + text)
    except:
        messagebox.showwarning("Warning", "Select a task to mark complete!")

def edit_task():
    try:
        index = listbox.curselection()[0]
        raw_data = tasks[index]   # task|date|time

        task, date, time = raw_data.split("|")

        # Clear boxes
        task_entry.delete(0, tk.END)
        date_entry.delete(0, tk.END)
        time_entry.delete(0, tk.END)

        # Insert correctly
        task_entry.insert(0, task)
        date_entry.insert(0, date)
        time_entry.insert(0, time)

        # Remove old task
        listbox.delete(index)
        tasks.pop(index)

    except:
        messagebox.showwarning("Warning", "Select a task to edit!")

# GUI
root = tk.Tk()
root.title("To-Do App - Task 04")
root.geometry("420x520")
root.resizable(False, False)

title = tk.Label(root, text="📝 TO-DO APP", font=("Arial", 22, "bold"))
title.pack(pady=10)

# Input fields
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Task").grid(row=0, column=0, padx=5, pady=5)
task_entry = tk.Entry(frame, width=30)
task_entry.grid(row=0, column=1, pady=5)

tk.Label(frame, text="Date (DD-MM-YYYY)").grid(row=1, column=0, padx=5, pady=5)
date_entry = tk.Entry(frame, width=30)
date_entry.grid(row=1, column=1, pady=5)

tk.Label(frame, text="Time (HH:MM)").grid(row=2, column=0, padx=5, pady=5)
time_entry = tk.Entry(frame, width=30)
time_entry.grid(row=2, column=1, pady=5)

# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add Task", width=12, command=add_task, bg="green", fg="white").grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Edit Task", width=12, command=edit_task, bg="orange").grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Delete Task", width=12, command=delete_task, bg="red", fg="white").grid(row=1, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="Mark Complete", width=12, command=mark_complete, bg="blue", fg="white").grid(row=1, column=1, padx=5, pady=5)

# Task List
list_label = tk.Label(root, text="Your Tasks", font=("Arial", 14, "bold"))
list_label.pack(pady=5)

listbox = tk.Listbox(root, width=45, height=12, font=("Arial", 11))
listbox.pack(pady=10)

root.mainloop()
