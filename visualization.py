import matplotlib.pyplot as plt

def show_charts(db, figsize=(12, 8)):
    # some of this was from stackoverflow ngl
    cat_totals = db.get_total_by_category()
    monthly = db.get_monthly_totals()
    all_expenses = db.get_all_expenses()
    if not all_expenses:
        import tkinter.messagebox as mb
        mb.showinfo("No Data", "Add some expenses first")
        return
    fig, axes = plt.subplots(2, 2, figsize=figsize)
    fig.suptitle('Expense Dashboard', fontsize=14, fontweight='bold')
    # pie chart: mostly works
    if cat_totals:
        ax1 = axes[0, 0]
        cats = list(cat_totals.keys())
        amts = list(cat_totals.values())
        ax1.pie(amts, labels=cats, autopct='%1.1f%%')
        ax1.set_title('By Category')
    # bar for category
    if cat_totals:
        ax2 = axes[0, 1]
        cats = list(cat_totals.keys())
        amts = list(cat_totals.values())
        ax2.bar(cats, amts, color='steelblue')
        ax2.set_title('Category Totals')
        ax2.set_ylabel('Amount (₹)')
        ax2.tick_params(axis='x', rotation=45) # fixes weird overlap? not sure why
    # line for months (time)
    if monthly:
        ax3 = axes[1, 0]
        months = sorted(monthly.keys())
        amounts = [monthly[m] for m in months]
        ax3.plot(months, amounts, marker='o')
        ax3.set_title('Monthly Trends')
        ax3.set_ylabel('Amount (₹)')
        ax3.tick_params(axis='x', rotation=45)
        ax3.grid(True, alpha=0.3)
    # bar for last 10
    if all_expenses:
        ax4 = axes[1, 1]
        recent = all_expenses[:10]
        amounts = [e['amount'] for e in recent]
        dates = [e['date'][-5:] for e in recent]
        ax4.bar(range(len(amounts)), amounts, color='coral')
        ax4.set_title('Recent (Last 10)')
        ax4.set_ylabel('Amount (₹)')
        ax4.set_xticks(range(len(dates)))
        ax4.set_xticklabels(dates, rotation=45)
    plt.tight_layout()
    plt.show()
