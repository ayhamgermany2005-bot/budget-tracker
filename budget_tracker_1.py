import csv
import os
from datetime import datetime

# ─── Data Storage ───────────────────────────────────────────────────────────
FILE = "budget_data.csv"

def load_data():
    if not os.path.exists(FILE):
        return []
    with open(FILE, newline="") as f:
        return list(csv.DictReader(f))

def save_entry(entry):
    file_exists = os.path.exists(FILE)
    with open(FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "type", "category", "amount", "description"])
        if not file_exists:
            writer.writeheader()
        writer.writerow(entry)

# ─── Core Functions ──────────────────────────────────────────────────────────
def add_entry(entry_type):
    print(f"\n── Add {entry_type.capitalize()} ──")
    category = input("Category (e.g. Food, Rent, Salary): ").strip()
    amount = float(input("Amount (€): "))
    description = input("Description (optional): ").strip()
    entry = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "type": entry_type,
        "category": category,
        "amount": amount,
        "description": description
    }
    save_entry(entry)
    print(f"✅ {entry_type.capitalize()} of €{amount:.2f} added successfully.")

def show_summary():
    data = load_data()
    if not data:
        print("\n⚠️  No data found. Add some entries first.")
        return

    total_income = sum(float(e["amount"]) for e in data if e["type"] == "income")
    total_expense = sum(float(e["amount"]) for e in data if e["type"] == "expense")
    balance = total_income - total_expense

    print("\n" + "="*40)
    print("       BUDGET SUMMARY REPORT")
    print("="*40)
    print(f"  Total Income:   €{total_income:,.2f}")
    print(f"  Total Expenses: €{total_expense:,.2f}")
    print(f"  Balance:        €{balance:,.2f}")
    print("="*40)

    # Breakdown by category
    categories = {}
    for e in data:
        if e["type"] == "expense":
            cat = e["category"]
            categories[cat] = categories.get(cat, 0) + float(e["amount"])

    if categories:
        print("\n  Expense Breakdown by Category:")
        print("  " + "-"*30)
        for cat, amt in sorted(categories.items(), key=lambda x: x[1], reverse=True):
            print(f"  {cat:<20} €{amt:,.2f}")
        print("="*40)

def show_history():
    data = load_data()
    if not data:
        print("\n⚠️  No data found.")
        return
    print("\n" + "="*60)
    print(f"  {'Date':<12} {'Type':<10} {'Category':<15} {'Amount':>8}  Description")
    print("  " + "-"*56)
    for e in data:
        t = e["type"].capitalize()
        sign = "+" if e["type"] == "income" else "-"
        print(f"  {e['date']:<12} {t:<10} {e['category']:<15} {sign}€{float(e['amount']):>6.2f}  {e['description']}")
    print("="*60)

def generate_chart():
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\n⚠️  matplotlib not installed. Run: pip install matplotlib")
        return

    data = load_data()
    if not data:
        print("\n⚠️  No data to chart.")
        return

    categories = {}
    for e in data:
        if e["type"] == "expense":
            cat = e["category"]
            categories[cat] = categories.get(cat, 0) + float(e["amount"])

    if not categories:
        print("\n⚠️  No expense data to chart.")
        return

    labels = list(categories.keys())
    values = list(categories.values())
    colors = ["#1F4E79", "#2E75B6", "#9DC3E6", "#BDD7EE", "#DEEAF1", "#70AD47", "#ED7D31"]

    fig, ax = plt.subplots(figsize=(8, 6))
    wedges, texts, autotexts = ax.pie(
        values, labels=labels, autopct="%1.1f%%",
        colors=colors[:len(labels)], startangle=140
    )
    ax.set_title("Expense Breakdown by Category", fontsize=14, fontweight="bold", color="#1F4E79")
    plt.tight_layout()
    plt.savefig("budget_chart.png", dpi=150)
    plt.show()
    print("✅ Chart saved as budget_chart.png")

# ─── Main Menu ───────────────────────────────────────────────────────────────
def main():
    print("\n" + "="*40)
    print("    💰 PERSONAL BUDGET TRACKER")
    print("="*40)

    while True:
        print("\n  1. Add Income")
        print("  2. Add Expense")
        print("  3. View Summary")
        print("  4. View History")
        print("  5. Generate Chart")
        print("  6. Exit")
        choice = input("\n  Select an option (1-6): ").strip()

        if choice == "1":
            add_entry("income")
        elif choice == "2":
            add_entry("expense")
        elif choice == "3":
            show_summary()
        elif choice == "4":
            show_history()
        elif choice == "5":
            generate_chart()
        elif choice == "6":
            print("\n  Goodbye! 👋\n")
            break
        else:
            print("  ⚠️  Invalid option. Please choose 1-6.")

if __name__ == "__main__":
    main()
