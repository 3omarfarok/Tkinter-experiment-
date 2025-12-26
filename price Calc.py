import tkinter as tk

def calculate_price():
    try:
        price = float(price_entry.get())
        discount = float(discount_entry.get())
        net_price = price - (price * discount / 100)
        result_label.config(text=f"Net Price: {net_price:.2f}")
    except ValueError:
        result_label.config(text="Please enter valid numbers")

root = tk.Tk()
root.title("Discount Calculator")
root.geometry("500x300")

tk.Label(root, text="Product Price:").pack()
price_entry = tk.Entry(root)
price_entry.pack()

tk.Label(root, text="Discount Percentage:").pack()
discount_entry = tk.Entry(root)
discount_entry.pack()

calc_button = tk.Button(root, text="Calculate", command=calculate_price)
calc_button.pack()

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()
