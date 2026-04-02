expenses = []

categories = {
    "Food": ["pizza", "burger", "food", "restaurant", "snack"],
    "Travel": ["bus", "train", "uber", "taxi", "auto"],
    "Shopping": ["shirt", "jeans", "shoes", "clothes"],
    "Other": []
}

def categorize(item):
    item = item.lower()
    for category in categories:
        for word in categories[category]:
            if word in item:
                return category
    return "Other"

def add_expense():
    item = input("Enter expense name: ")
    amount = float(input("Enter amount: "))

    category = categorize(item)

    expenses.append({
        "item": item,
        "amount": amount,
        "category": category
    })

    print(f"Added under {category} category ✅")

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

    print("\n--- Expense Summary ---")
    print("Total:", total)

    for cat in category_total:
        print(f"{cat}: {category_total[cat]}")

def main():
    while True:
        print("\n1. Add Expense")
        print("2. Show Summary")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_summary()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice")

main()