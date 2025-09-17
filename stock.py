import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import Tk, Entry
import json
import os

class StockAppGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Stock Management System")
        
        self.inventory = {}
        self.load_data()
        
        # Create UI elements
        self.create_widgets()
    
    def load_data(self):
        if os.path.exists('inventory.json'):
            with open('inventory.json') as f:
                self.inventory = json.load(f)
    
    def save_data(self):
        with open('inventory.json', 'w') as f:
            json.dump(self.inventory, f, indent=4)
    
    def create_widgets(self):
        # Notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(padx=10, pady=10, fill='both', expand=True)
        
        # Inventory Tab
        self.inventory_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.inventory_tab, text='Inventory')
        
        # Add Item Frame
        add_frame = ttk.LabelFrame(self.inventory_tab, text="Add/Update Item", padding=10)
        add_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(add_frame, text="Item ID:").grid(row=0, column=0, sticky='w')
        self.item_id_entry = ttk.Entry(add_frame)
        self.item_id_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(add_frame, text="Name:").grid(row=1, column=0, sticky='w')
        self.name_entry = ttk.Entry(add_frame)
        self.name_entry.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(add_frame, text="Quantity:").grid(row=2, column=0, sticky='w')
        self.quantity_entry = ttk.Entry(add_frame)
        self.quantity_entry.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(add_frame, text="Price:").grid(row=3, column=0, sticky='w')
        self.price_entry = ttk.Entry(add_frame)
        self.price_entry.grid(row=3, column=1, padx=5, pady=5)
        
        ttk.Button(add_frame, text="Add/Update", command=self.add_update_item).grid(row=4, column=0, columnspan=2, pady=5)
        
        # Inventory Treeview
        self.tree = ttk.Treeview(self.inventory_tab, columns=('ID', 'Name', 'Quantity', 'Price'), show='headings')
        self.tree.heading('ID', text='ID')
        self.tree.heading('Name', text='Name')
        self.tree.heading('Quantity', text='Quantity')
        self.tree.heading('Price', text='Price')
        self.tree.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Search Frame
        search_frame = ttk.Frame(self.inventory_tab)
        search_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(search_frame, text="Search:").pack(side='left')
        self.search_entry = ttk.Entry(search_frame)
        self.search_entry.pack(side='left', padx=5, fill='x', expand=True)
        ttk.Button(search_frame, text="Search", command=self.search_items).pack(side='left')
        ttk.Button(search_frame, text="Show All", command=self.display_inventory).pack(side='left', padx=5)
        
        # Delete button
        ttk.Button(self.inventory_tab, text="Delete Selected", command=self.delete_item).pack(pady=5)
        
        # Reports Tab (placeholder)
        reports_tab = ttk.Frame(self.notebook)
        self.notebook.add(reports_tab, text='Reports')
        ttk.Label(reports_tab, text="Reports will be displayed here").pack(pady=20)
        
        # Initial display
        self.display_inventory()
    
    def add_update_item(self):
        item_id= self.item_id_entry.get()
        name = self.name_entry.get()
        quantity = self.quantity_entry.get()
        price = self.price_entry.get()
        
        if not all([*item_id, name, quantity, price]):
            messagebox.showerror("Error", "All fields are required")
            return
        
        try:
            quantity = int(quantity)
            price = float(price)
        except ValueError:
            messagebox.showerror("Error", "Quantity must be integer and price must be number")
            return
        
        self.inventory[item_id] = {
            'name': name,
            'quantity': quantity,
            'price': price
        }
        self.save_data()
        self.display_inventory()
        messagebox.showinfo("Success", "Item added/updated successfully")
        
        # Clear fields
        self.item_id_entry.delete(0, 'end')
        self.name_entry.delete(0, 'end')
        self.quantity_entry.delete(0, 'end')
        self.price_entry.delete(0, 'end')
    
    def display_inventory(self):
        # Clear tree
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Add items
        for item_id, details in self.inventory.items():
            self.tree.insert('', 'end', values=(
                item_id,
                details['name'],
                details['quantity'],
                details['price']
            ))
    
    def search_items(self):
        term = self.search_entry.get().lower()
        if not term:
            self.display_inventory()
            return
        
        # Clear tree
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Add matching items
        for item_id, details in self.inventory.items():
            if (term in item_id.lower() or term in details['name'].lower()):
                self.tree.insert('', 'end', values=(
                    item_id,
                    details['name'],
                    details['quantity'],
                    details['price']
                ))
    
    def delete_item(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "No item selected")
            return
        
        item_id = self.tree.item(selected[0])['values'][0]
        del self.inventory[*item_id]
        self.save_data()
        self.display_inventory()
    
        messagebox.showinfo("Success", "Item deleted successfully")

     

if __name__ == "__main__":
    root = tk.Tk()
    app = StockAppGUI(root)
    root.mainloop()