import tkinter as tk
'''Imports Tkinter module
tk is an alias for easy access'''

def press(v):
    entry.insert(tk.END,v)
'''Called when a number or operator button is clicked
Inserts the pressed value at the end of Entry widget'''

#Clear function
def clear():
    entry.delete(0, tk.END)
'''Clears the calculator screen
Deletes all characters from index 0 to END'''

#Calculation function
def calc():
    try:
        result = eval(entry.get())
        '''entry.get() retrives the expression (e.g. 5+3)
        eval() evaluates the string as a python expression''' 

        entry.delete(0,tk.END)
        entry.insert(0, result)
        '''Displays the result of expression'''
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Invalid Expression")
        '''Handles invalid expression (e.g. 5++)
        Displays "error" instead of crashing'''

#Main window function
root = tk.Tk()
'''Creates the main application '''

root.title("Calculator")
'''sets window title'''

root.configure(bg="#1e1e1e")
'''Sets the background color (dark theme)'''

root.resizable(False, False)

#Entry Widgets (Display Screen)
entry = tk.Entry(
    root,
    font=("Times new Roman", 20),
    bg="#2d2d2d",
    fg="white",
    bd=0,
    justify="right"
)

entry.grid(row=0, column=0, columnspan=4, padx=12, pady=12, ipady=10)
'''Place entry at top
columnspan=4 makes it strch across 4 columns'''

#Button Labels
buttons= [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]
#Represents Button Creation
r=1
c=0
'''Rows and column counters for grid layout'''\

for b in buttons: #iterate through eaxh button labs
    cmd = calc if b == "=" else lambda x=b: press(x)
    '''if button is "=', cal calc()
    otherwise call press() with the button value
    lambda x=b prevents late binding issue'''

    tk.Button(
        root,
        text=b,
        command=cmd,  #threelines creates button widgets
        font=("Calibri", 14),
        width=5,
        height=2,
        bg="#ff9500" if b in "+-*/" else "#3a3a3a",
        #Operator button are Orange, Number buttons are grey
        fg="white",
        bd=0,
    ).grid(row=r, column=c, padx=6, pady=6)

    c+=1
    #after 4 columns, move to next row
    if c==4:
        r+=1
        c=0
    #Moves to next row after 4 buttons

#Clear Button
tk.Button(
    root,
    text="C", 
    command=clear,
    font=("Calibri", 14),
    bg="#f3bf3b",
    fg="white",
    bd=0,
    width=22,
    height=2
).grid(row=r, column=0, columnspan=4, pady=8)
'''Clear the calculator
spans across all columns'''

#Event loop
root.mainloop()
'''Keeps the window running
Listens for users interaction''' 