import tkinter as tk

# Function to update expression
def click_button(item):
    global expression
    expression = expression + str(item)
    input_text.set(expression)

# Function to clear screen
def clear_button():
    global expression
    expression = ""
    input_text.set("")

# Function to evaluate expression
def equal_button():
    try:
        global expression
        result = str(eval(expression)) # eval evaluates the string expression
        input_text.set(result)
        expression = result
    except:
        input_text.set("Error")
        expression = ""

# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(False, False)

expression = ""
input_text = tk.StringVar()

# Entry widget (for display)
input_frame = tk.Frame(root)
input_frame.pack()

input_field = tk.Entry(input_frame, textvariable=input_text, font=('arial', 18, 'bold'), width=22, bd=5, insertwidth=4, bg="lightgray", justify="right")
input_field.grid(row=0, column=0)
input_field.pack(ipady=10)

# Buttons
btns_frame = tk.Frame(root)
btns_frame.pack()

# Button layout
buttons = [
    ('7', '8', '9', '/'),
    ('4', '5', '6', '*'),
    ('1', '2', '3', '-'),
    ('0', '.', '=', '+')
]

for r, row in enumerate(buttons):
    for c, char in enumerate(row):
        if char == "=":
            tk.Button(btns_frame, text=char, width=10, height=3, bg="lightblue",
                      command=lambda ch=char: equal_button()).grid(row=r, column=c, columnspan=2)
        else:
            tk.Button(btns_frame, text=char, width=5, height=3,
                      command=lambda ch=char: click_button(ch)).grid(row=r, column=c)

# Clear button
tk.Button(root, text="Clear", width=34, height=3, bg="red", fg="white", command=clear_button).pack()

# Run app
root.mainloop()
