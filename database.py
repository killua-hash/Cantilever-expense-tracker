import sqlite3

class ExpenseDatabase:
    def __init__(self, db_name="expenses.db"):
        self.db_name = db_name
        self.conn = sqlite3.connect(db_name) # idk, this just makes a file??
        self.create_tables()
    
    def create_tables(self):
        # made this by copying something from stack
        cursor = self.conn.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, amount REAL, category TEXT, description TEXT, date TEXT)")
        self.conn.commit()

    def add_expense(self, amount, category, description, date):
        # could probably check amount is a number here TODO
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO expenses (amount, category, description, date) VALUES (?, ?, ?, ?)", (amount, category, description, date))
        self.conn.commit()
        return True

    def get_all_expenses(self):
        # select everything from the table
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM expenses ORDER BY date DESC")
        rows = cursor.fetchall()
        result = []
        for row in rows:
            result.append({'id': row[0], 'amount': row[1], 'category': row[2], 'description': row[3], 'date': row[4]})
        return result

    def get_expenses_by_category(self, category):
        # filter (my teacher showed me this)
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM expenses WHERE category = ? ORDER BY date DESC", (category,))
        rows = cursor.fetchall()
        result = []
        for row in rows:
            result.append({'id': row[0], 'amount': row[1], 'category': row[2], 'description': row[3], 'date': row[4]})
        return result

    def get_categories(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT DISTINCT category FROM expenses")
        rows = cursor.fetchall()
        categories = []
        for row in rows:
            categories.append(row[0])
        return categories

    def get_total_by_category(self):
        # got this working after 3 tries");
        cursor = self.conn.cursor()
        cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
        rows = cursor.fetchall()
        totals = {}
        for row in rows:
            totals[row[0]] = row[1]
        return totals

    def get_monthly_totals(self):
        # i think this works for year-month
        cursor = self.conn.cursor()
        cursor.execute("SELECT SUBSTR(date, 1, 7), SUM(amount) FROM expenses GROUP BY SUBSTR(date, 1, 7)")
        rows = cursor.fetchall()
        monthly = {}
        for row in rows:
            monthly[row[0]] = row[1]
        return monthly

    def delete_expense(self, expense_id):
        # just delete by id (copied)
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        self.conn.commit()
        return True

    def close(self):
        self.conn.close()

