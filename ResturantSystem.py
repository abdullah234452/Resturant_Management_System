from tkinter import *

menu = {
    "Karahi": 900,
    "Burger": 300,
    "Pepsi": 150,
    "Salad": 200
}

orders = []

def show_menu():
    menu_text = ""
    
    for item, price in menu.items():
        menu_text += f"{item} : Rs {price}\n"

    output_label.config(text=menu_text)


def take_order():
    item = order_entry.get()

    if item in menu:
        orders.append(item)
        output_label.config(text=f"{item} added to your order")
    else:
        output_label.config(text=f"{item} is not available")


def view_order():
    if len(orders) == 0:
        output_label.config(text="No order placed")
    else:
        output_label.config(text=f"Your Order:\n{orders}")


def view_bill():
    total = 0

    for item in orders:
        total += menu[item]

    output_label.config(text=f"Total Bill = Rs {total}")


def exit_system():
    root.destroy()


root = Tk()
root.title("Shinwari Restaurant System")
root.geometry("600x500")
root.config(bg="lightyellow")

title = Label(
    root,
    text="Welcome to Shinwari Restaurant",
    font=("Arial", 18, "bold"),
    bg="lightyellow",
    fg="darkred"
)
title.pack(pady=10)

order_label = Label(
    root,
    text="Enter Item Name:",
    font=("Arial", 12),
    bg="lightyellow"
)
order_label.pack()

order_entry = Entry(root, font=("Arial", 12), width=30)
order_entry.pack(pady=5)

menu_btn = Button(
    root,
    text="Show Menu",
    font=("Arial", 12),
    width=20,
    command=show_menu
)
menu_btn.pack(pady=5)

order_btn = Button(
    root,
    text="Take Order",
    font=("Arial", 12),
    width=20,
    command=take_order
)
order_btn.pack(pady=5)

view_order_btn = Button(
    root,
    text="View Order",
    font=("Arial", 12),
    width=20,
    command=view_order
)
view_order_btn.pack(pady=5)

bill_btn = Button(
    root,
    text="View Bill",
    font=("Arial", 12),
    width=20,
    command=view_bill
)
bill_btn.pack(pady=5)

exit_btn = Button(
    root,
    text="Exit",
    font=("Arial", 12),
    width=20,
    command=exit_system
)
exit_btn.pack(pady=5)

output_label = Label(
    root,
    text="",
    font=("Arial", 14),
    bg="white",
    width=50,
    height=15,
    relief="solid",
    anchor="nw",
    justify="left"
)
output_label.pack(pady=15)

root.mainloop()