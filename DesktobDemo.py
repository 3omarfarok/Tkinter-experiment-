from tkinter import *
from tkinter import ttk
from tkinter import scrolledtext

# Create the main window
root = Tk()

# ---------------------
root.title("Just A Demo Login")
root.geometry("600x700")  # Set the window size
root.config(bg="#dbf0ff")
# ---------------------

login_label = Label(root, text="Login Page", font=("Arial", 15), bg="#dbf0ff")
login_label.pack(padx=12, pady=12)

username = StringVar()
country=StringVar()

input_label = Label(root, text="Enter Your Name :")
input_label.pack(padx=5, pady=5)

input_entry = Entry(root, textvariable=username, bg="white", fg="black")
input_entry.pack(padx=5, pady=5)

menu_select=ttk.Combobox(root,width=12 ,textvariable=country)
menu_select['value']=["Egypt","KSA" , "USA" , "AG"]
menu_select.pack(padx=5,pady=5)
menu_select.current(1)

check_box=Label(root,text="Language You have")
check_box.pack(pady=5)
check_box1=Checkbutton(root,text="En" ,state="normal")
check_box1.pack()
check_box2=Checkbutton(root,text="Ar" ,state="normal")
check_box2.pack()
check_box3=Checkbutton(root,text="Fr" ,state="active")
check_box3.pack()

radio_Label=Label(root,text="Choose Your Gender")
radio_Label.pack(pady=10 , padx=5)

radio_btn=Radiobutton(root , text="Gay like Gad",value="female",state="normal")
radio_btn.pack(pady=5 , padx=5)
radio_btn2=Radiobutton(root , text="Gay like Belal",value="male",state="normal")
radio_btn2.pack(pady=5 , padx=5)

textArea_label=Label(root , text="Write where do you Want")
textArea= scrolledtext.ScrolledText(root , width=20 , height=5)
textArea.pack(pady=5)


def login_Handler():
    greeting.config(text=f"Hi {username.get()} From {country.get()} Why are you GAY")

submitBtn = Button(root, text="Submit", command=login_Handler)
submitBtn.pack(padx=5, pady=5)

greeting = Label(root, text="")
greeting.pack(padx=5, pady=5)

# Run the application
root.mainloop()
