import tkinter as tk
from tkinter import messagebox
import json
import os

FILE_NAME = "tasks.json"

# ---------- FILE HANDLING ----------
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

def save_tasks():
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)

# ---------- MAIN WINDOW ----------
root = tk.Tk()
root.title("To-Do List App")
root.geometry("500x550")
root.resizable(False, False)

tasks = load_tasks()

# ---------- HEADER ----------
header = tk.Frame(root, bg="#4f86a3", height=60)
header.pack(fill=tk.X)

title = tk.Label(
    header,
    text="📝  My To-Do List",
    font=("Segoe UI", 16, "bold"),
    bg="#4f86a3",
    fg="white"
)
title.pack(pady=15)

# ---------- INPUT AREA ----------
input_frame = tk.Frame(root, pady=10)
input_frame.pack()

task_entry = tk.Entry(input_frame, font=("Segoe UI", 11), width=30)
task_entry.pack(side=tk.LEFT, padx=10)

def add_task():
    text = task_entry.get().strip()
    if text == "":
        messagebox.showwarning("Warning", "Enter a task")
        return
    tasks.append({"text": text, "done": False})
    task_entry.delete(0, tk.END)
    save_tasks()
    refresh_tasks()

add_btn = tk.Button(
    input_frame,
    text="Add Task",
    bg="#5cb85c",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    width=12,
    command=add_task
)
add_btn.pack(side=tk.LEFT)

# ---------- TASK LIST ----------
list_frame = tk.Frame(root)
list_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

listbox = tk.Listbox(
    list_frame,
    font=("Segoe UI", 11),
    height=15,
    yscrollcommand=scrollbar.set,
    selectbackground="#cce5ff"
)
listbox.pack(fill=tk.BOTH, expand=True)

scrollbar.config(command=listbox.yview)

def refresh_tasks():
    listbox.delete(0, tk.END)
    for task in tasks:
        prefix = "✔ " if task["done"] else ""
        listbox.insert(tk.END, prefix + task["text"])

refresh_tasks()

# ---------- BUTTON ACTIONS ----------
def mark_complete():
    try:
        index = listbox.curselection()[0]
        tasks[index]["done"] = True
        save_tasks()
        refresh_tasks()
    except:
        messagebox.showwarning("Select Task", "Please select a task")

def delete_task():
    try:
        index = listbox.curselection()[0]
        tasks.pop(index)
        save_tasks()
        refresh_tasks()
    except:
        messagebox.showwarning("Select Task", "Please select a task")

def clear_all():
    if messagebox.askyesno("Confirm", "Clear all tasks?"):
        tasks.clear()
        save_tasks()
        refresh_tasks()

# ---------- BOTTOM BUTTONS ----------
bottom_frame = tk.Frame(root, pady=10)
bottom_frame.pack()

complete_btn = tk.Button(
    bottom_frame,
    text="✔ Mark Complete",
    bg="#5bc0de",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    width=15,
    command=mark_complete
)
complete_btn.pack(side=tk.LEFT, padx=5)

delete_btn = tk.Button(
    bottom_frame,
    text="✖ Delete Task",
    bg="#d9534f",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    width=15,
    command=delete_task
)
delete_btn.pack(side=tk.LEFT, padx=5)

clear_btn = tk.Button(
    bottom_frame,
    text="Clear All",
    bg="#f0ad4e",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    width=15,
    command=clear_all
)
clear_btn.pack(side=tk.LEFT, padx=5)

# ---------- FOOTER ----------
footer = tk.Label(
    root,
    text="Select a task and use buttons to manage it",
    font=("Segoe UI", 9),
    fg="gray"
)
footer.pack(pady=5)

# ---------- START ----------
root.mainloop()
