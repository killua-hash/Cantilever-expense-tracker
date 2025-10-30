import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from database import ExpenseDatabase

class ExpenseTrackerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker")
        self.root.geometry("900x600")
        
        self.db = ExpenseDatabase()
        
        self.create_widgets() # hope this works
        self.refresh_list()
    
    def create_widgets(self):
        input_frame = ttk.LabelFrame(self.root, text="Add Expense", padding="10")
        input_frame.grid(row=0, column=0, padx=10, pady=10, sticky=tk.W+tk.E)
        
        ttk.Label(input_frame, text="Amount:").grid(row=0, column=0, padx=5)
        self.amount = ttk.Entry(input_frame, width=20)
        self.amount.grid(row=0, column=1, padx=5)
        
        ttk.Label(input_frame, text="Category:").grid(row=0, column=2, padx=5)
        self.category = ttk.Combobox(input_frame, width=15)
        self.category['values'] = ('Food', 'Transport', 'Utilities', 'Entertainment', 'Shopping', 'Health', 'Education', 'Other')
        self.category.set('Food')
        self.category.grid(row=0, column=3, padx=5)
        
        ttk.Label(input_frame, text="Description:").grid(row=1, column=0, padx=5, pady=5)
        self.description = ttk.Entry(input_frame, width=50)
        self.description.grid(row=1, column=1, columnspan=3, padx=5, pady=5, sticky=tk.W+tk.E)
        
        ttk.Label(input_frame, text="Date:").grid(row=2, column=0, padx=5, pady=5)
        self.date = ttk.Entry(input_frame, width=20)
        self.date.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.date.grid(row=2, column=1, padx=5, pady=5, sticky=tk.W)
        
        ttk.Button(input_frame, text="Add", command=self.add_expense).grid(row=2, column=2, columnspan=2, padx=5)
        
        filter_frame = ttk.Frame(self.root)
        filter_frame.grid(row=1, column=0, padx=10, pady=5, sticky=tk.W+tk.E)
        
        ttk.Label(filter_frame, text="Filter:").grid(row=0, column=0, padx=5)
        self.filter = ttk.Combobox(filter_frame, state="readonly", width=20)
        self.filter['values'] = ('All', 'Food', 'Transport', 'Utilities', 'Entertainment', 'Shopping', 'Health', 'Education', 'Other')
        self.filter.set('All')
        self.filter.grid(row=0, column=1, padx=5)
        self.filter.bind('<<ComboboxSelected>>', lambda e: self.refresh_list()) # it just refreshes
        
        ttk.Button(filter_frame, text="View Reports", command=self.show_reports).grid(row=0, column=2, padx=5)
        ttk.Button(filter_frame, text="View Charts", command=self.show_charts).grid(row=0, column=3, padx=5)
        
        list_frame = ttk.LabelFrame(self.root, text="Expenses", padding="10")
        list_frame.grid(row=2, column=0, padx=10, pady=10, sticky=tk.W+tk.E+tk.N+tk.S)
        
        scroll = ttk.Scrollbar(list_frame)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.tree = ttk.Treeview(list_frame, columns=("ID", "Date", "Amount", "Category", "Description"), show="headings", height=15, yscrollcommand=scroll.set)
        scroll.config(command=self.tree.yview)
        
        self.tree.heading("ID", text="ID")
        self.tree.heading("Date", text="Date")
        self.tree.heading("Amount", text="Amount")
        self.tree.heading("Category", text="Category")
        self.tree.heading("Description", text="Description")
        
        self.tree.column("ID", width=50)
        self.tree.column("Date", width=100)
        self.tree.column("Amount", width=100)
        self.tree.column("Category", width=120)
        self.tree.column("Description", width=400)
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        ttk.Button(self.root, text="Delete Selected", command=self.delete_expense).grid(row=3, column=0, pady=10)
        
        self.root.rowconfigure(2, weight=1)
        self.root.columnconfigure(0, weight=1)
    
    def add_expense(self):
        try:
            amount = float(self.amount.get())
            category = self.category.get()
            desc = self.description.get()
            date = self.date.get()
            if amount <= 0:
                messagebox.showerror("Error", "Amount must be positive")
                return
            self.db.add_expense(amount, category, desc, date) # hope this doesn't break
            messagebox.showinfo("Success", "Expense added!")
            self.refresh_list()
            self.amount.delete(0, tk.END)
            self.description.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Invalid amount")
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def refresh_list(self):
        for item in self.tree.get_children():
            self.tree.delete(item) # delete everything, maybe too slow lol
        filter_value = self.filter.get()
        if filter_value == "All":
            expenses = self.db.get_all_expenses()
        else:
            expenses = self.db.get_expenses_by_category(filter_value)
        for exp in expenses:
            self.tree.insert("", tk.END, values=(exp['id'], exp['date'], f"₹{exp['amount']:.2f}", exp['category'], exp['description']))
    
    def delete_expense(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select an expense")
            return
        if messagebox.askyesno("Confirm", "Delete this expense?"):
            item = self.tree.item(selected[0])
            expense_id = item['values'][0]
            self.db.delete_expense(expense_id)
            self.refresh_list()
    
    def show_reports(self):
        report_window = tk.Toplevel(self.root)
        report_window.title("Expense Reports")
        report_window.geometry("600x500")
        
        notebook = ttk.Notebook(report_window)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        cat_frame = ttk.Frame(notebook)
        notebook.add(cat_frame, text="By Category")
        cat_text = tk.Text(cat_frame, wrap=tk.WORD)
        cat_scroll = ttk.Scrollbar(cat_frame, command=cat_text.yview)
        cat_text.config(yscrollcommand=cat_scroll.set)
        cat_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        cat_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        totals = self.db.get_total_by_category() # only works if expenses exist
        if totals:
            total_all = sum(totals.values())
            cat_text.insert(tk.END, f"{'Category':<20} {'Amount':<15} {'%':<10}\n\n")
            for cat, amt in sorted(totals.items(), key=lambda x: x[1], reverse=True):
                pct = (amt / total_all) * 100
                cat_text.insert(tk.END, f"{cat:<20} ₹{amt:<14.2f} {pct:.1f}%\n")
            cat_text.insert(tk.END, f"\nTotal: ₹{total_all:.2f}")
        else:
            cat_text.insert(tk.END, "No expenses yet")
        cat_text.config(state=tk.DISABLED)
        month_frame = ttk.Frame(notebook)
        notebook.add(month_frame, text="By Month")
        month_text = tk.Text(month_frame, wrap=tk.WORD)
        month_scroll = ttk.Scrollbar(month_frame, command=month_text.yview)
        month_text.config(yscrollcommand=month_scroll.set)
        month_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        month_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        monthly = self.db.get_monthly_totals()
        if monthly:
            month_text.insert(tk.END, f"{'Month':<15} {'Total':<15}\n\n")
            for month, amt in sorted(monthly.items(), reverse=True):
                month_text.insert(tk.END, f"{month:<15} ₹{amt:<14.2f}\n")
        else:
            month_text.insert(tk.END, "No expenses yet")
        month_text.config(state=tk.DISABLED)
    
    def show_charts(self):
        try:
            import matplotlib.pyplot as plt
            from visualization import show_charts
            show_charts(self.db)
        except ImportError:
            messagebox.showerror("Error", "Install matplotlib: pip install matplotlib")
    
    def close(self):
        self.db.close()
