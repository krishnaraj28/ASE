# === Monthly Report Generator ===
print("=== Monthly Report Generator ===")

income = float(input("Enter total income for the month: "))
expenses = float(input("Enter total expenses for the month: "))
savings = income - expenses
if income < 0 or expenses < 0:
    print("Income or expenses cannot be negative!")
else:
    print(f"Total Income: ₹{income}")
    print(f"Total Expenses: ₹{expenses}")
    print(f"Net Savings: ₹{savings}")

# TODO (Reviewer): Consider adding percentage of savings