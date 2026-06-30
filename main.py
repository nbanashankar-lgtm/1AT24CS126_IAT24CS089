import tkinter as tk
from tkinter import ttk, messagebox
import os
from datetime import datetime

class RestaurantBillingSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Billing System - VTU Mini Project")
        self.root.geometry("1000x650")
        self.root.minsize(800, 500)

        # Configure styling & colors
        self.bg_color = "#2C3E50"
        self.panel_bg = "#ECF0F1"
        self.root.configure(bg=self.bg_color)

        # Data variables
        self.order_items = {}  # Format: {item_name: {'price': price, 'qty': qty, 'total': total}}
        self.cgst_rate = 0.025  # 2.5%
        self.sgst_rate = 0.025  # 2.5%

        # Menu Catalog
        self.menu_data = {
            "Starters": {
                "Paneer Tikka": 180.0,
                "Veg Crispy": 150.0,
                "Gobi Manchurian": 130.0,
                "French Fries": 100.0,
                "Masala Papad": 50.0
            },
            "Main Course": {
                "Paneer Butter Masala": 220.0,
                "Dal Makhani": 180.0,
                "Veg Biryani": 190.0,
                "Butter Naan": 45.0,
                "Jeera Rice": 140.0
            },
            "Beverages": {
                "Masala Chai": 30.0,
                "Cold Coffee": 90.0,
                "Sweet Lassi": 70.0,
                "Fresh Lime Soda": 60.0,
                "Mineral Water": 20.0
            },
            "Desserts": {
                "Gulab Jamun (2 pcs)": 60.0,
                "Rasgulla (2 pcs)": 60.0,
                "Vanilla Ice Cream": 80.0,
                "Brownie with Fudge": 130.0
            }
        }

        self.setup_ui()

    def setup_ui(self):
        # Header Title
        header_frame = tk.Frame(self.root, bg="#1A252F", pady=15)
        header_frame.pack(fill=tk.X)
        title_label = tk.Label(
            header_frame, 
            text="RESTAURANT BILLING & ORDER MANAGEMENT SYSTEM", 
            font=("Arial", 18, "bold"), 
            bg="#1A252F", 
            fg="white"
        )
        title_label.pack()

        # Main Content Container
        main_frame = tk.Frame(self.root, bg=self.bg_color, padx=15, pady=15)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Left Panel: Menu Selection
        left_panel = tk.LabelFrame(main_frame, text=" Select Menu Items ", font=("Arial", 12, "bold"), bg=self.panel_bg, padx=15, pady=15)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=(0, 10))

        # Category selection
        tk.Label(left_panel, text="Category:", font=("Arial", 11, "bold"), bg=self.panel_bg).grid(row=0, column=0, sticky=tk.W, pady=8)
        self.category_var = tk.StringVar()
        self.category_combo = ttk.Combobox(left_panel, textvariable=self.category_var, state="readonly", font=("Arial", 10), width=22)
        self.category_combo['values'] = list(self.menu_data.keys())
        self.category_combo.grid(row=0, column=1, pady=8)
        self.category_combo.bind("<<ComboboxSelected>>", self.on_category_change)

        # Item selection
        tk.Label(left_panel, text="Item Name:", font=("Arial", 11, "bold"), bg=self.panel_bg).grid(row=1, column=0, sticky=tk.W, pady=8)
        self.item_var = tk.StringVar()
        self.item_combo = ttk.Combobox(left_panel, textvariable=self.item_var, state="readonly", font=("Arial", 10), width=22)
        self.item_combo.grid(row=1, column=1, pady=8)
        self.item_combo.bind("<<ComboboxSelected>>", self.on_item_change)

        # Price Display
        tk.Label(left_panel, text="Price (₹):", font=("Arial", 11, "bold"), bg=self.panel_bg).grid(row=2, column=0, sticky=tk.W, pady=8)
        self.price_var = tk.StringVar(value="0.00")
        tk.Label(left_panel, textvariable=self.price_var, font=("Arial", 11), bg=self.panel_bg, fg="#27AE60", anchor="w").grid(row=2, column=1, sticky=tk.W, pady=8)

        # Quantity Entry
        tk.Label(left_panel, text="Quantity:", font=("Arial", 11, "bold"), bg=self.panel_bg).grid(row=3, column=0, sticky=tk.W, pady=8)
        self.qty_var = tk.StringVar(value="1")
        qty_entry = tk.Entry(left_panel, textvariable=self.qty_var, font=("Arial", 11), width=10)
        qty_entry.grid(row=3, column=1, sticky=tk.W, pady=8)

        # Add to Order Button
        add_btn = tk.Button(
            left_panel, 
            text="Add to Order", 
            command=self.add_to_order,  # Properly bound event handler
            bg="#27AE60", 
            fg="white", 
            font=("Arial", 11, "bold"), 
            padx=10, 
            pady=6,
            cursor="hand2"
        )
        add_btn.grid(row=4, column=0, columnspan=2, pady=(20, 10), sticky="ew")

        # Set default category
        if self.menu_data:
            self.category_combo.current(0)
            self.on_category_change(None)

        # Right Panel: Current Order & Summary
        right_panel = tk.Frame(main_frame, bg=self.bg_color)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Order Table Frame
        table_frame = tk.LabelFrame(right_panel, text=" Current Order Table ", font=("Arial", 12, "bold"), bg=self.panel_bg, padx=10, pady=10)
        table_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        # Treeview for Order Items
        columns = ("Item Name", "Price", "Qty", "Total")
        self.order_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=10)
        self.order_tree.heading("Item Name", text="Item Name")
        self.order_tree.heading("Price", text="Price (₹)")
        self.order_tree.heading("Qty", text="Qty")
        self.order_tree.heading("Total", text="Total (₹)")

        self.order_tree.column("Item Name", width=200, anchor=tk.W)
        self.order_tree.column("Price", width=80, anchor=tk.E)
        self.order_tree.column("Qty", width=60, anchor=tk.CENTER)
        self.order_tree.column("Total", width=90, anchor=tk.E)

        tree_scroll = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.order_tree.yview)
        self.order_tree.configure(yscroll=tree_scroll.set)

        self.order_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        # Bottom Action Buttons & Summary
        bottom_frame = tk.Frame(right_panel, bg=self.bg_color)
        bottom_frame.pack(fill=tk.X)

        # Actions Panel
        actions_frame = tk.LabelFrame(bottom_frame, text=" Actions ", font=("Arial", 11, "bold"), bg=self.panel_bg, padx=10, pady=10)
        actions_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        remove_btn = tk.Button(
            actions_frame, 
            text="Remove Selected", 
            command=self.remove_selected,  # Properly bound event handler
            bg="#E74C3C", 
            fg="white", 
            font=("Arial", 10, "bold"), 
            pady=6,
            cursor="hand2"
        )
        remove_btn.pack(fill=tk.X, pady=4)

        new_order_btn = tk.Button(
            actions_frame, 
            text="New Order", 
            command=self.new_order,  # Properly bound event handler
            bg="#F39C12", 
            fg="white", 
            font=("Arial", 10, "bold"), 
            pady=6,
            cursor="hand2"
        )
        new_order_btn.pack(fill=tk.X, pady=4)

        generate_btn = tk.Button(
            actions_frame, 
            text="Generate Bill & Save Receipt", 
            command=self.generate_bill,  # Properly bound event handler
            bg="#2980B9", 
            fg="white", 
            font=("Arial", 10, "bold"), 
            pady=8,
            cursor="hand2"
        )
        generate_btn.pack(fill=tk.X, pady=(10, 4))

        # Bill Summary Panel
        summary_frame = tk.LabelFrame(bottom_frame, text=" Bill Summary ", font=("Arial", 11, "bold"), bg=self.panel_bg, padx=15, pady=10)
        summary_frame.pack(side=tk.RIGHT, fill=tk.BOTH, width=280)

        self.subtotal_var = tk.StringVar(value="₹0.00")
        self.cgst_var = tk.StringVar(value="₹0.00")
        self.sgst_var = tk.StringVar(value="₹0.00")
        self.grand_total_var = tk.StringVar(value="₹0.00")

        tk.Label(summary_frame, text="Subtotal:", font=("Arial", 10), bg=self.panel_bg).grid(row=0, column=0, sticky=tk.W, pady=3)
        tk.Label(summary_frame, textvariable=self.subtotal_var, font=("Arial", 10, "bold"), bg=self.panel_bg).grid(row=0, column=1, sticky=tk.E, pady=3)

        tk.Label(summary_frame, text="CGST (2.5%):", font=("Arial", 10), bg=self.panel_bg).grid(row=1, column=0, sticky=tk.W, pady=3)
        tk.Label(summary_frame, textvariable=self.cgst_var, font=("Arial", 10), bg=self.panel_bg).grid(row=1, column=1, sticky=tk.E, pady=3)

        tk.Label(summary_frame, text="SGST (2.5%):", font=("Arial", 10), bg=self.panel_bg).grid(row=2, column=0, sticky=tk.W, pady=3)
        tk.Label(summary_frame, textvariable=self.sgst_var, font=("Arial", 10), bg=self.panel_bg).grid(row=2, column=1, sticky=tk.E, pady=3)

        ttk.Separator(summary_frame, orient='horizontal').grid(row=3, column=0, columnspan=2, sticky='ew', pady=5)

        tk.Label(summary_frame, text="Grand Total:", font=("Arial", 11, "bold"), bg=self.panel_bg, fg="#C0392B").grid(row=4, column=0, sticky=tk.W, pady=3)
        tk.Label(summary_frame, textvariable=self.grand_total_var, font=("Arial", 12, "bold"), bg=self.panel_bg, fg="#C0392B").grid(row=4, column=1, sticky=tk.E, pady=3)

    def on_category_change(self, event):
        category = self.category_var.get()
        if category in self.menu_data:
            items = list(self.menu_data[category].keys())
            self.item_combo['values'] = items
            if items:
                self.item_combo.current(0)
                self.on_item_change(None)

    def on_item_change(self, event):
        category = self.category_var.get()
        item = self.item_var.get()
        if category in self.menu_data and item in self.menu_data[category]:
            price = self.menu_data[category][item]
            self.price_var.set(f"{price:.2f}")

    def add_to_order(self):
        item_name = self.item_var.get()
        if not item_name:
            messagebox.showwarning("Warning", "Please select a menu item.")
            return

        try:
            qty = int(self.qty_var.get())
            if qty <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid positive integer for quantity.")
            return

        price = float(self.price_var.get())

        # If item already exists in order, increase quantity
        if item_name in self.order_items:
            self.order_items[item_name]['qty'] += qty
            self.order_items[item_name]['total'] = self.order_items[item_name]['qty'] * price
        else:
            self.order_items[item_name] = {
                'price': price,
                'qty': qty,
                'total': price * qty
            }

        # Reset quantity field to 1
        self.qty_var.set("1")

        # Refresh UI Table & Totals
        self.refresh_order_table()
        self.recalculate_totals()

    def remove_selected(self):
        selected_row = self.order_tree.selection()
        if not selected_row:
            messagebox.showwarning("Selection Error", "Please select an item from the table to remove.")
            return

        item_values = self.order_tree.item(selected_row[0])['values']
        item_name = str(item_values[0])

        if item_name in self.order_items:
            del self.order_items[item_name]

        self.refresh_order_table()
        self.recalculate_totals()

    def refresh_order_table(self):
        # Clear existing rows in Treeview
        for item in self.order_tree.get_children():
            self.order_tree.delete(item)

        # Re-populate
        for item_name, data in self.order_items.items():
            self.order_tree.insert(
                "", 
                tk.END, 
                values=(item_name, f"{data['price']:.2f}", data['qty'], f"{data['total']:.2f}")
            )

    def recalculate_totals(self):
        subtotal = sum(data['total'] for data in self.order_items.values())
        cgst = subtotal * self.cgst_rate
        sgst = subtotal * self.sgst_rate
        grand_total = subtotal + cgst + sgst

        self.subtotal_var.set(f"₹{subtotal:.2f}")
        self.cgst_var.set(f"₹{cgst:.2f}")
        self.sgst_var.set(f"₹{sgst:.2f}")
        self.grand_total_var.set(f"₹{grand_total:.2f}")

    def new_order(self):
        if self.order_items:
            confirm = messagebox.askyesno("Confirm New Order", "Are you sure you want to clear the current order?")
            if not confirm:
                return

        self.order_items.clear()
        self.refresh_order_table()
        self.recalculate_totals()
        if self.menu_data:
            self.category_combo.current(0)
            self.on_category_change(None)
        self.qty_var.set("1")

    def generate_bill(self):
        if not self.order_items:
            messagebox.showwarning("Empty Order", "Cannot generate bill for an empty order. Please add items first.")
            return

        subtotal = sum(data['total'] for data in self.order_items.values())
        cgst = subtotal * self.cgst_rate
        sgst = subtotal * self.sgst_rate
        grand_total = subtotal + cgst + sgst

        # Create receipts folder if not exists
        receipts_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "receipts")
        os.makedirs(receipts_dir, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        receipt_filename = f"Receipt_{timestamp}.txt"
        filepath = os.path.join(receipts_dir, receipt_filename)

        # Generate receipt text
        receipt_text = []
        receipt_text.append("=====================================================")
        receipt_text.append("             VTU RESTAURANT & DINING                 ")
        receipt_text.append("       Mini-Project Billing System Receipt           ")
        receipt_text.append("=====================================================")
        receipt_text.append(f"Date & Time : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        receipt_text.append(f"Receipt No  : {timestamp}")
        receipt_text.append("-----------------------------------------------------")
        receipt_text.append(f"{'Item Name':<22} {'Price':>8} {'Qty':>5} {'Total':>10}")
        receipt_text.append("-----------------------------------------------------")

        for item_name, data in self.order_items.items():
            name_display = item_name[:20]
            receipt_text.append(f"{name_display:<22} {data['price']:>8.2f} {data['qty']:>5} {data['total']:>10.2f}")

        receipt_text.append("-----------------------------------------------------")
        receipt_text.append(f"{'Subtotal':<36} ₹{subtotal:>10.2f}")
        receipt_text.append(f"{'CGST (2.5%)':<36} ₹{cgst:>10.2f}")
        receipt_text.append(f"{'SGST (2.5%)':<36} ₹{sgst:>10.2f}")
        receipt_text.append("=====================================================")
        receipt_text.append(f"{'GRAND TOTAL':<36} ₹{grand_total:>10.2f}")
        receipt_text.append("=====================================================")
        receipt_text.append("           Thank you for dining with us!             ")
        receipt_text.append("=====================================================")

        full_receipt = "\n".join(receipt_text)

        # Write to file
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(full_receipt)
        except Exception as e:
            messagebox.showerror("File Error", f"Failed to save receipt: {str(e)}")
            return

        # Show success receipt popup
        messagebox.showinfo(
            "Bill Generated & Saved", 
            f"Receipt successfully saved as:\n{receipt_filename}\n\nGrand Total: ₹{grand_total:.2f}"
        )

if __name__ == "__main__":
    root = tk.Tk()
    app = RestaurantBillingSystem(root)
    root.mainloop()
