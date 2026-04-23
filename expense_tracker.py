import pandas as pd
import matplotlib.pyplot as plt
import os

FILE_NAME = "expenses.csv"

# Load existing data or create new
if os.path.exists(FILE_NAME):
    df = pd.read_csv(FILE_NAME)
else:
    df = pd.DataFrame(columns=["Name", "Category", "Amount"])

def add_expense():
    name = input("Enter expense name: ")
    category = input("Enter category (Food, Travel, Bills, Other): ")
    amount = float(input("Enter amount: "))

    global df
    new_data = pd.DataFrame([[name, category, amount]], columns=df.columns)
    df = pd.concat([df, new_data], ignore_index=True)

    df.to_csv(FILE_NAME, index=False)
    print("✅ Expense added successfully!\n")

def show_summary():
    if df.empty:
        print("No expenses recorded.\n")
        return

    print("\n📊 Total Spending:", df["Amount"].sum())
    print("\n📂 Spending by Category:")
    print(df.groupby("Category")["Amount"].sum())
    print()

def show_graph():
    if df.empty:
        print("No data to plot.\n")
        return

    category_sum = df.groupby("Category")["Amount"].sum()

    category_sum.plot(kind="bar")
    plt.title("Spending by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.show()

def menu():
    while True:
        print("==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. Show Summary")
        print("3. Show Graph")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_summary()
        elif choice == "3":
            show_graph()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice\n")

menu()
