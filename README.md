Expense Tracker (for Cantilever internship)

This is my Python GUI project created for my Cantilever internship. It is a basic expense tracker where you can add your expenses, view them, and analyze with simple reports and charts.

Features:
- Add expenses with an amount, category, description, and date
- View all expenses in a table
- Filter expenses by category
- Delete expenses
- View summary reports (totals by category and by month)
- Display charts (pie, bar, and line graphs)—Matplotlib is used for this
- Data is stored in a local SQLite database file (created automatically)

How to run:
1. Make sure Python (3.7 or above) is installed.
2. Install Matplotlib:
   pip install matplotlib
3. Run the app:
   python main.py
   The GUI window will open. Enter your expenses and use the features.

Notes:
- All amounts are in INR (₹).
- The database file (expenses.db) is created after you first add an expense.
- Code uses Tkinter for the interface and may require running from a local shell.

Project files:
- main.py         — application entry point
- gui.py          — all the user interface code
- database.py     — handles saving and reading expenses
- visualization.py — code for the charts
- requirements.txt — needed packages
- README.md       — project description (this file)

Acknowledgments:
Thanks to my mentors and friends who helped when I got stuck, and to the open source community for useful code examples and documentation.

Future improvements:
- Export data to CSV
- Add budget warnings
- More chart types if required

If you need to check or change the code, each part is commented as needed.