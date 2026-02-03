import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import os

# ---------------- Database Setup ----------------
DB_FILE = os.path.join(os.path.dirname(__file__), "expenses.db")

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT
        )
    """)
    conn.commit()
    conn.close()

def add_expense(amount, category, date):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO expenses (amount, category, date) VALUES (?, ?, ?)",
                   (amount, category, date))
    conn.commit()
    conn.close()

def get_all_expenses():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses ORDER BY id")
    data = cursor.fetchall()
    conn.close()
    return data

def delete_expense(expense_id):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()
    conn.close()

# ---------------- GUI Setup ----------------
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("650x600")
root.configure(bg="#f0f2f5")

# ---------------- Top Navbar ----------------
frame_navbar = tk.Frame(root, bg="#1F2937", height=50)
frame_navbar.pack(side=tk.TOP, fill=tk.X)

navbar_label = tk.Label(frame_navbar, text="💰 Expense Tracker", bg="#1F2937", fg="white",
                        font=("Segoe UI", 14, "bold"))
navbar_label.pack(side=tk.LEFT, padx=20)

tagline_label = tk.Label(frame_navbar, text="Track your expenses easily", bg="#1F2937",
                         fg="#D1D5DB", font=("Segoe UI", 10))
tagline_label.pack(side=tk.LEFT, padx=10)

total_label = tk.Label(frame_navbar, text="Total Expenses: $0.00", bg="#1F2937",
                       fg="white", font=("Segoe UI", 10, "bold"))
total_label.pack(side=tk.RIGHT, padx=20)

# ----- Search Bar -----
search_var = tk.StringVar()
search_entry = tk.Entry(frame_navbar, textvariable=search_var, font=("Segoe UI", 10), width=20,
                        bd=0, highlightthickness=1, highlightcolor="#4f46e5")
search_entry.pack(side=tk.RIGHT, padx=10)
search_entry.insert(0, "Search...")

def clear_search_placeholder(event):
    if search_entry.get() == "Search...":
        search_entry.delete(0, tk.END)

search_entry.bind("<FocusIn>", clear_search_placeholder)

# ---------------- Input Fields ----------------
frame_top = tk.Frame(root, bg="#f0f2f5", pady=10)
frame_top.pack(fill=tk.X, padx=20, pady=(10,0))

FONT_LABEL = ("Segoe UI", 10)
FONT_ENTRY = ("Segoe UI", 10)
FONT_BUTTON = ("Segoe UI", 10, "bold")

tk.Label(frame_top, text="Amount:", bg="#f0f2f5", font=FONT_LABEL).grid(row=0, column=0, padx=5, pady=5, sticky="w")
entry_amount = tk.Entry(frame_top, font=FONT_ENTRY, width=20, bd=0, highlightthickness=2,
                        highlightcolor="#4f46e5", relief="flat")
entry_amount.grid(row=0, column=1, padx=5, pady=5)
entry_amount.configure(bg="white", fg="#111827", insertbackground="#4f46e5")

tk.Label(frame_top, text="Category:", bg="#f0f2f5", font=FONT_LABEL).grid(row=1, column=0, padx=5, pady=5, sticky="w")
categories = ["Food", "Transport", "Entertainment", "Bills", "Shopping", "Other"]
category_var = tk.StringVar()
entry_category = ttk.Combobox(frame_top, textvariable=category_var, values=categories,
                              font=FONT_ENTRY, width=18, state='normal')
entry_category.grid(row=1, column=1, padx=5, pady=5)
category_var.set(categories[0])

tk.Label(frame_top, text="Date (DD/MM/YYYY):", bg="#f0f2f5", font=FONT_LABEL).grid(row=2, column=0, padx=5, pady=5, sticky="w")
entry_date = tk.Entry(frame_top, font=FONT_ENTRY, width=20, bd=0, highlightthickness=2,
                      highlightcolor="#555294", relief="flat")
entry_date.grid(row=2, column=1, padx=5, pady=5)
entry_date.configure(bg="white", fg="#111827", insertbackground="#4f46e5")

# ----- Buttons -----
frame_buttons = tk.Frame(frame_top, bg="#f0f2f5")
frame_buttons.grid(row=3, column=0, columnspan=2, pady=10)

btn_add = tk.Button(frame_buttons, text="Add Expense", bg="#6b68a4", fg="white",
                    font=FONT_BUTTON, relief="flat", padx=15, pady=5, cursor="hand2")
btn_add.pack(side=tk.LEFT, padx=5)

btn_delete = tk.Button(frame_buttons, text="Delete Selected", bg="#8d5858", fg="white",
                       font=FONT_BUTTON, relief="flat", padx=15, pady=5, cursor="hand2")
btn_delete.pack(side=tk.LEFT, padx=5)

# ---------------- Expense Table ----------------
frame_table = tk.Frame(root, bg="#f0f2f5", pady=10)
frame_table.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0,10))

columns = ("ID", "Amount", "Category", "Date")
tree = ttk.Treeview(frame_table, columns=columns, show="headings", height=15)

style = ttk.Style()
style.theme_use("default")
style.configure("Treeview", font=("Segoe UI", 10), rowheight=25,
                background="#ffffff", fieldbackground="#ffffff")
style.map('Treeview', background=[('selected', "#585587")], foreground=[('selected', 'white')])

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center")

tree.tag_configure('default', foreground="#111827")
tree.pack(fill=tk.BOTH, expand=True)

# ---------------- Footer ----------------
frame_footer = tk.Frame(root, bg="#1F2937", height=30)
frame_footer.pack(side=tk.BOTTOM, fill=tk.X)
footer_label = tk.Label(frame_footer, text="Expense Tracker v1.0 | Total Items: 0 | No expenses yet",
                        bg="#1F2937", fg="#D1D5DB", font=("Segoe UI", 9))
footer_label.pack(side=tk.LEFT, padx=10)

# ---------------- GUI Functions ----------------
def animate_total(new_total):
    current = float(total_label['text'].split('$')[1])
    steps = 20
    step_value = (new_total - current) / steps
    def step(i=0):
        nonlocal current
        if i < steps:
            current += step_value
            total_label.config(text=f"Total Expenses: ${current:.2f}")
            root.after(20, lambda: step(i+1))
        else:
            total_label.config(text=f"Total Expenses: ${new_total:.2f}")
    step()

def update_footer(expenses_list):
    total_items = len(expenses_list)
    last_expense = expenses_list[-1] if expenses_list else None
    if last_expense:
        footer_text = f"Expense Tracker v1.0 | Total Items: {total_items} | Last Added: {last_expense[2]} ${last_expense[1]}"
    else:
        footer_text = f"Expense Tracker v1.0 | Total Items: {total_items} | No expenses yet"
    footer_label.config(text=footer_text)

def refresh_expense_list():
    query = search_var.get().lower()
    tree.delete(*tree.get_children())
    total = 0
    all_expenses = get_all_expenses()
    for expense in all_expenses:
        if query in ("", "search...") or query in str(expense[2]).lower() or query in str(expense[0]):
            tree.insert("", tk.END, values=(expense[0], expense[1], expense[2], expense[3]))
            total += expense[1]
    animate_total(total)
    update_footer(all_expenses)

def submit_expense():
    try:
        amount_val = float(entry_amount.get())
    except ValueError:
        messagebox.showerror("Error", "Amount must be a number")
        return
    category_val = category_var.get()
    date_val = entry_date.get()
    if not category_val:
        messagebox.showerror("Error", "Category required")
        return
    add_expense(amount_val, category_val, date_val)
    entry_amount.delete(0, tk.END)
    entry_date.delete(0, tk.END)
    category_var.set(categories[0])
    refresh_expense_list()
    messagebox.showinfo("Success", "Expense added!")

def delete_selected():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Warning", "Select an expense to delete")
        return
    expense_id = tree.item(selected[0])['values'][0]
    delete_expense(expense_id)
    refresh_expense_list()
    messagebox.showinfo("Deleted", "Expense deleted successfully")

def filter_expenses(*args):
    refresh_expense_list()

# Attach button and search functions
btn_add.config(command=submit_expense)
btn_delete.config(command=delete_selected)
search_var.trace("w", filter_expenses)

# ---------------- Initialize ----------------
init_db()
refresh_expense_list()
root.mainloop()
