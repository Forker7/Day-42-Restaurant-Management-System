import tkinter as tk
from tkinter import messagebox,ttk



class RestaurantManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Management System")
        self.root.geometry("800x600")

        self.menu_items = {
            "Dal bhat": 2.25,
            "Momo": 1.50,
            "Butter chicken": 5.25,
            "Biryani": 3.75,
            "Masala Dosa": 2.60,
            "Panner Tikka": 4.10

        }
    
        self.exchange_rate = 151.94

        self.setup_background(root)

        frame = ttk.Frame(root, padding="20")
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        ttk.Label(frame, text="Welcome to the Restaurant Management System", font=("Arial", 16)).grid(row=0, column=0, columnspan=2, pady=10)

        self.menu_labels = {}
        self.menu_quantities = {}

        for i, (item, price) in enumerate(self.menu_items.items()):
            ttk.Label(frame, text=f"{item} - ${price:.2f}", font=("Arial", 12)).grid(row=i+1, column=0, sticky=tk.W)
            
            quantity_entry = ttk.Entry(frame, width=5)
            quantity_entry.grid(row=i+1, column=1)
            self.menu_quantities[item] = quantity_entry

        self.currency_var = tk.StringVar()
        ttk.Label(
            frame, text="Select Currency:", font=("Arial", 12)
        ).grid(row=len(self.menu_items) + 1, column=0, pady=10, sticky=tk.W)
        currency_combobox = ttk.Combobox(frame, textvariable=self.currency_var, values=["USD", "NPR"], state="readonly")
        currency_combobox.grid(row=len(self.menu_items) + 1, column=1, pady=10, sticky=tk.W
                             
        )

        calculate_button = ttk.Button(frame, text="Calculate Total", command=self.calculate_total)
        calculate_button.grid(row=len(self.menu_items) + 2, column=0, columnspan=2, pady=10)
    def setup_background(self, root):
        background_image = tk.PhotoImage(file="pngtree-showing-the-front-of-restaurants-vector-png-image_13009444.png")
        background_label = tk.Label(root, image=background_image)
        background_label.image = background_image
        background_label.place(relwidth=1, relheight=1)
    def calculate_total(self):
        total = 0.0
        for item, price in self.menu_items.items():
            quantity_str = self.menu_quantities[item].get()
            if quantity_str.isdigit():
                quantity = int(quantity_str)
                total += price * quantity
            else:
                messagebox.showerror("Invalid Input", f"Please enter a valid quantity for {item}.")
                return

        selected_currency = self.currency_var.get()
        if selected_currency == "NPR":
            total *= self.exchange_rate

        messagebox.showinfo("Total Amount", f"The total amount is: {total:.2f} {selected_currency}")
if __name__ == "__main__":
    root = tk.Tk()
    app = RestaurantManagementSystem(root)
    root.mainloop()
