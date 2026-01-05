import tkinter as tk
from tkinter import messagebox
from pymongo import MongoClient

# ---------------- DATABASE CONNECTION ---------------- #

try:
    client = MongoClient("mongodb+srv://kashishInamdar:oFQkpRN7c3KpeDhe@cluster0.ecpcz.mongodb.net/")
    db = client["expense_db"]
    expense_collection = db["expenses"]
except Exception as e:
    print("Database connection error:", e)

# ---------------- FUNCTIONS ---------------- #

def add_expense():
    title = entry_title.get()
    amount = entry_amount.get()
    category = entry_category.get()

    if title == "" or amount == "" or category == "":
        messagebox.showerror("Error", "All fields are required")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Error", "Amount must be a number")
        return

    expense_collection.insert_one({
        "title": title,
        "amount": amount,
        "category": category
    })

    messagebox.showinfo("Success", "Expense Added Successfully")
    clear_fields()
    view_expenses()


def view_expenses():
    listbox.delete(0, tk.END)
    for expense in expense_collection.find():
        listbox.insert(
            tk.END,
            f"{expense['title']} | ₹{expense['amount']} | {expense['category']}"
        )


def clear_fields():
    entry_title.delete(0, tk.END)
    entry_amount.delete(0, tk.END)
    entry_category.delete(0, tk.END)


def delete_expense():
    selected = listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Select an expense to delete")
        return

    expense_text = listbox.get(selected[0])
    title = expense_text.split(" | ")[0]

    expense_collection.delete_one({"title": title})
    messagebox.showinfo("Success", "Expense Deleted")
    view_expenses()

# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Expense Tracker")
root.geometry("500x500")
root.resizable(False, False)

tk.Label(root, text="Expense Tracker", font=("Arial", 18, "bold")).pack(pady=10)

# Input Frame
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Title").grid(row=0, column=0, padx=5, pady=5)
entry_title = tk.Entry(frame, width=25)
entry_title.grid(row=0, column=1)

tk.Label(frame, text="Amount").grid(row=1, column=0, padx=5, pady=5)
entry_amount = tk.Entry(frame, width=25)
entry_amount.grid(row=1, column=1)

tk.Label(frame, text="Category").grid(row=2, column=0, padx=5, pady=5)
entry_category = tk.Entry(frame, width=25)
entry_category.grid(row=2, column=1)

# Buttons
tk.Button(root, text="Add Expense", width=20, command=add_expense).pack(pady=5)
tk.Button(root, text="View Expenses", width=20, command=view_expenses).pack(pady=5)
tk.Button(root, text="Delete Selected Expense", width=20, command=delete_expense).pack(pady=5)

# Listbox
listbox = tk.Listbox(root, width=60, height=12)
listbox.pack(pady=10)

root.mainloop()
