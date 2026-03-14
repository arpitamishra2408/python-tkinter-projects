import tkinter as tk

root= tk.Tk()
root.title("Calculator")
root.geometry("400x420")
for i in range(4):
    root.columnconfigure(i, weight=1)
root.resizable(False,False)

display_var = tk.StringVar()
expression = ""

display = tk.Entry(
    root, 
    textvariable=display_var, 
    font=("Arial", 24),
    justify='right', 
    bd=10, 
    relief="sunken"
)
display.grid(row=0, column=0, columnspan=4, sticky="nsew")

def press(value):
    global expression
    expression += str(value)
    display_var.set(expression)
    
def calculate():
    global expression
    try:
        result = str(eval(expression))
        display_var.set(result)
        expression = result
    except:
        display_var.set("Error")
        expression = ""
        
def clear():
    global expression
    expression = ""
    display_var.set("")

#list of lists  
buttons = [
    ["7", "8", "9", "+"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "*"],
    ["0", "=", "C", "/"],
]

for row_index, row in enumerate(buttons):
    for col_index, btn_text in enumerate(row):
        if btn_text == "=":
            cmd = calculate
        elif btn_text == "C":
            cmd = clear
        else:
            cmd = lambda val=btn_text: press(val)
        
        tk.Button(
            root,
            text=btn_text,
            command=cmd,
            font=("Arial", 18),
            width=4,
            height=2,
            bg="#f0f0f0"
        ).grid(row=row_index+1, column=col_index, padx=5, pady=5)

root.mainloop()