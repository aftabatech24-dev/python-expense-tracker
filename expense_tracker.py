class Expense:
    def __init__(self, description, amount):
        self.description = description
        self.amount = amount


class ExpenseTracker:
    def __init__(self, owner):
        self.owner = owner
        # Dictionary mapping category names (strings) to lists of Expense objects
        self.categories = {}

    def add_expense(self, category_name, description, amount):
        if amount <= 0:
            print("⚠️ Expense amount must be greater than zero.")
            return

        expense = Expense(description, amount)
        category_key = category_name.strip().title()

        if category_key not in self.categories:
            self.categories[category_key] = []

        self.categories[category_key].append(expense)
        print(f"✅ Added '${description}' (${amount:.2f}) to [{category_key}].")

    def show_summary(self):
        print("\n" + "=" * 35)
        print(f"📊 Expense Summary for {self.owner}")
        print("=" * 35)

        if not self.categories:
            print(" No expenses recorded yet.")
            print("=" * 35)
            return

        grand_total = 0.0

        # Loop through dictionary items (Key: Category, Value: List of Expense objects)
        for category, expense_list in self.categories.items():
            cat_total = sum(item.amount for item in expense_list)
            grand_total += cat_total

            print(f"\n📂 {category} (Total: ${cat_total:.2f}):")
            for item in expense_list:
                print(f"   • {item.description}: ${item.amount:.2f}")

        print("-" * 35)
        print(f"💰 Total Spending: ${grand_total:.2f}")
        print("=" * 35)


# --- Program Execution ---
def main():
    print("Welcome to Personal Expense Tracker!")
    name = input("Enter your name: ")
    tracker = ExpenseTracker(name)

    while True:
        print("\n[1] Add Expense  [2] View Summary  [3] Exit")
        choice = input("Choose an option (1-3): ")

        if choice == "1":
            cat = input("Enter category (e.g., Food, Rent, Travel): ")
            desc = input("Enter description: ")
            try:
                amt = float(input("Enter amount ($): "))
                tracker.add_expense(cat, desc, amt)
            except ValueError:
                print("⚠️ Invalid number format.")
        elif choice == "2":
            tracker.show_summary()
        elif choice == "3":
            print(f"Goodbye, {name}!")
            break
        else:
            print("Invalid selection, enter 1-3.")


if __name__ == "__main__":
    main()
