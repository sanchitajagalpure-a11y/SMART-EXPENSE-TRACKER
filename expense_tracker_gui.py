import tkinter as tk
from tkinter import messagebox

expenses = []

categories = {
    "Food": ["pizza", "burger", "food", "restaurant", "snack"],
    "Travel": ["bus", "train", "uber", "taxi", "auto"],
    "Shopping": ["shirt", "jeans", "shoes", "clothes"]
}

def categorize(item):
    item = item.lower()
    for category in categories:
        for word in categories[category]:
            if word in item:
                return category
    return "Other"

def add_expense():
    item = entry_item.get()
    amount = entry_amount.get()

    if item == "" or amount == "":
        messagebox.showwarning("Input Error", "Please enter all fields")
        return

    try:
        amount = float(amount)
    except:
        messagebox.showerror("Error", "Enter valid amount")
        return

    category = categorize(item)

    expenses.append({
        "item": item,
        "amount": amount,
        "category": category
    })

    output_text.insert(tk.END, f"Added: {item} - ₹{amount} ({category})\n")

    entry_item.delete(0, tk.END)
    entry_amount.delete(0, tk.END)

def show_summary():
    total = 0
    category_total = {}

    for expense in expenses:
        total += expense["amount"]
        cat = expense["category"]

        if cat in category_total:
            category_total[cat] += expense["amount"]
        else:
            category_total[cat] = expense["amount"]

    output_text.insert(tk.END, "\n--- Summary ---\n")
    output_text.insert(tk.END, f"Total: ₹{total}\n")

    for cat in category_total:
        output_text.insert(tk.END, f"{cat}: ₹{category_total[cat]}\n")

# UI Window
root = tk.Tk()
root.title("Smart Expense Tracker")
root.geometry("400x500")
root.config(bg="#1e1e2f")

# Title
title = tk.Label(root, text="💸 Expense Tracker", font=("Arial", 16, "bold"), bg="#1e1e2f", fg="white")
title.pack(pady=10)

# Entry Fields
entry_item = tk.Entry(root, width=30)
entry_item.pack(pady=5)
entry_item.insert(0, "Enter expense (e.g., pizza)")

entry_amount = tk.Entry(root, width=30)
entry_amount.pack(pady=5)
entry_amount.insert(0, "Enter amount")

# Buttons
btn_add = tk.Button(root, text="Add Expense", command=add_expense, bg="#4CAF50", fg="white")
btn_add.pack(pady=5)

btn_summary = tk.Button(root, text="Show Summary", command=show_summary, bg="#2196F3", fg="white")
btn_summary.pack(pady=5)

# Output Box
output_text = tk.Text(root, height=15, width=40)
output_text.pack(pady=10)

root.mainloop()