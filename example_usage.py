# example of using the database module

from database import ExpenseDatabase
from datetime import datetime, timedelta

# create database
db = ExpenseDatabase("test.db")

# today's date
today = datetime.now().strftime("%Y-%m-%d")

# add some test expenses
print("Adding expenses...")
db.add_expense(25.50, "Food", "Lunch", today)
db.add_expense(15.00, "Transport", "Bus pass", today)
db.add_expense(50.00, "Shopping", "New shoes", today)

# add expenses from last week
last_week = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
db.add_expense(100.00, "Utilities", "Electric bill", last_week)
db.add_expense(20.00, "Entertainment", "Movies", last_week)

# get all expenses
print("\nAll expenses:")
expenses = db.get_all_expenses()
for e in expenses:
    print(f"₹{e['amount']:.2f} - {e['category']} - {e['description']} - {e['date']}")

# get category totals
print("\nTotal by category:")
totals = db.get_total_by_category()
for cat in totals:
    print(f"{cat}: ₹{totals[cat]:.2f}")

# get monthly totals
print("\nMonthly totals:")
monthly = db.get_monthly_totals()
for month in monthly:
    print(f"{month}: ₹{monthly[month]:.2f}")

db.close()
print("\nDone!")
