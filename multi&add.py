from tkinter import *


def add():
    num1= int(number1_entry.get())
    num2= int(number2_entry.get())
    result = num1 + num2
    result_label.configure(text=result)

def multi():
    num1= int(number1_entry.get())
    num2= int(number2_entry.get())
    result = num1 * num2
    result_label.configure(text=result)


app = Tk()
app.title("multiply 2 numbers")
app.geometry("500x300")


number1_label=Label(app,text="Enter First Num: ").pack()
number1_entry=Entry(app)
number1_entry.pack(pady=5)
number2_label=Label(app,text="Enter Second Num: ").pack()
number2_entry=Entry(app)
number2_entry.pack(pady=5)

add_button = Button(app, text="Add", command=add)
add_button.pack()

multi_button = Button(app, text="Multiply", command=multi)
multi_button.pack(pady=5)

result_label = Label(app, text="")
result_label.pack()


app.mainloop()