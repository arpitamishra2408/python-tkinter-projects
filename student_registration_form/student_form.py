import tkinter as tk #pytho's built in GUI library
from tkinter import messagebox #messagebox is a sub-module in tkinter that provides a simple way to display message boxes to the user

#Creating the Window
root = tk.Tk() #creates the main application window
root.title("Student Registration Form") #sets the title of the window
root.geometry("400x350")#sets the size of the window

#Variables
name_var= tk.StringVar() #StringVar is a class in tkinter that provides a way to manage the value of a widget, such as an Entry widget, and allows you to retrieve or set the value of the widget easily.
age_var= tk.StringVar()
gender_var= tk.StringVar()
course_var= tk.StringVar()  
phone_var= tk.StringVar()

#Labels and Entry fields
tk.Label(root, text="Name:").grid(row=0, column=0, padx=10, pady=8, sticky="w")
tk.Entry(root, textvariable=name_var, width=25).grid(row=0, column=1, padx=10, pady=8)

tk.Label(root, text="Age:").grid(row=1, column=0, padx=10, pady=8, sticky="w")
tk.Entry(root, textvariable=age_var, width=25).grid(row=1, column=1, padx=10, pady=8)

tk.Label(root, text="Course:").grid(row=3, column=0, padx=10, pady=8, sticky="w")
tk.Entry(root, textvariable=course_var, width=25).grid(row=3, column=1, padx=10, pady=8)

tk.Label(root, text="Phone:").grid(row=4, column=0, padx=10, pady=8, sticky="w")
tk.Entry(root, textvariable=phone_var, width=25).grid(row=4, column=1, padx=10, pady=8)

#rdiobuttons
tk.Label(root, text="Gender:").grid(row=2, column=0, padx=10, pady=8, sticky="w")
tk.Radiobutton(root, text="Male",   variable=gender_var, value="Male").grid(row=2, column=1, sticky="w")
tk.Radiobutton(root, text="Female", variable=gender_var, value="Female").grid(row=2, column=1)
tk.Radiobutton(root, text="Other",  variable=gender_var, value="Other").grid(row=2, column=1, sticky="e")

#submit function
def submit_form():
    name   = name_var.get()
    age    = age_var.get()
    gender = gender_var.get()
    course = course_var.get()
    phone  = phone_var.get()

    if name == "" or age == "" or gender == "" or course == "" or phone == "":
        messagebox.showwarning("Missing Info", "Please fill all fields!")
        return

    details = (
        f"Name   : {name}\n"
        f"Age    : {age}\n"
        f"Gender : {gender}\n"
        f"Course : {course}\n"
        f"Phone  : {phone}"
    )

    messagebox.showinfo("Student Details", details)

#Reset function    
def reset_form():
    name_var.set("")
    age_var.set("")
    gender_var.set("")
    course_var.set("")
    phone_var.set("")

#buttons    
tk.Button(root, text="Submit", command=submit_form, bg="green", fg="white", width=10).grid(row=5, column=0, pady=15, padx=10)
tk.Button(root, text="Reset",  command=reset_form,  bg="red",   fg="white", width=10).grid(row=5, column=1, pady=15, padx=10)

root.mainloop()