import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("To-Do List")
root.geometry("400x450")
root.resizable(False, False)

#task input
task_var = tk.StringVar()

tk.Label(root, text="Enter Task:", font=("Arial", 13)).pack(pady=10)

task_entry = tk.Entry(root, textvariable=task_var, font=("Arial", 13), width=30)
task_entry.pack(pady=5)

#listbox
listbox = tk.Listbox(
    root,
    font=("Arial", 13),
    width=35,
    height=12,
    selectmode=tk.SINGLE,
    activestyle="dotbox",
    bd=5
)
listbox.pack(pady=10)

#buttons for adding tasks
def add_task():
    task = task_var.get().strip()

    if task == "":
        messagebox.showwarning("Empty", "Please enter a task!")
        return

    listbox.insert(tk.END, task)
    task_var.set("")

#deleting the tasks
def delete_task():
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("No Selection", "Please select a task to delete!")
        return

    listbox.delete(tk.ANCHOR)
    
#clear  button
def clear_all():
    if listbox.size() == 0:
        messagebox.showinfo("Empty", "List is already empty!")
        return

    confirm = messagebox.askyesno("Confirm", "Delete all tasks?")
    if confirm:
        listbox.delete(0, tk.END)

#buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)

tk.Button(btn_frame, text="Add",      command=add_task,   font=("Arial", 12), bg="green", fg="white", width=8).grid(row=0, column=0, padx=8)
tk.Button(btn_frame, text="Delete",   command=delete_task, font=("Arial", 12), bg="red",   fg="white", width=8).grid(row=0, column=1, padx=8)
tk.Button(btn_frame, text="Clear All",command=clear_all,  font=("Arial", 12), bg="gray",  fg="white", width=8).grid(row=0, column=2, padx=8)

root.mainloop()