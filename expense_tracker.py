expenses = []

while True:
    name = input("Enter expense name (or 'q' to quit): ")
    if name == 'q':
        break
    amount = float(input("Enter amount: "))
    expenses.append(amount)

print("Total Expense:", sum(expenses))
