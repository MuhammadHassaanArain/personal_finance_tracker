import datetime
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

from features.transactions.transactions import load_transactions
from features.budgets.budgets import load_budgets

def spending_by_category():
    """Displays a bar chart of spending by category for the current month."""
    console = Console()
    transactions = load_transactions()

    spending = {}
    current_month = datetime.datetime.now().month
    current_year = datetime.datetime.now().year
    total_spending = 0

    for t in transactions:
        if t['type'] == 'Expense' and t['date'].month == current_month and t['date'].year == current_year:
            category = t['category']
            total_spending += t['amount']
            if category in spending:
                spending[category] += t['amount']
            else:
                spending[category] = t['amount']

    if not spending:
        console.print("[bold yellow]No expenses recorded for the current month.[/bold yellow]")
        return

    table = Table(title="Spending by Category (Current Month)")
    table.add_column("Category", style="cyan")
    table.add_column("Amount", justify="right", style="red")
    table.add_column("Percentage", justify="right", style="yellow")
    table.add_column("Chart", width=30)

    sorted_spending = sorted(spending.items(), key=lambda item: item[1], reverse=True)
    max_amount = sorted_spending[0][1] if sorted_spending else 0

    for category, amount in sorted_spending:
        percentage = (amount / total_spending) * 100 if total_spending > 0 else 0
        
        bar_length = int((amount / max_amount) * 20) if max_amount > 0 else 0
        bar = "█" * bar_length

        table.add_row(
            category,
            f"{amount / 100:.2f}",
            f"{percentage:.1f}%",
            f"[bold red]{bar}[/bold red]"
        )

    console.print(table)

def monthly_financial_report():
    """Generates a financial report for the current month."""
    console = Console()
    transactions = load_transactions()
    budgets = load_budgets()

    current_month = datetime.datetime.now().month
    current_year = datetime.datetime.now().year

    total_income = 0
    total_expense = 0
    spending_by_cat = {}

    for t in transactions:
        if t['date'].month == current_month and t['date'].year == current_year:
            if t['type'] == 'Income':
                total_income += t['amount']
            else:
                total_expense += t['amount']
                cat = t['category']
                spending_by_cat[cat] = spending_by_cat.get(cat, 0) + t['amount']

    net_savings = total_income - total_expense
    top_5_expenses = sorted(spending_by_cat.items(), key=lambda item: item[1], reverse=True)[:5]

    budgets_met = 0
    budgets_exceeded = 0
    if budgets:
        for cat, budget_amount in budgets.items():
            if spending_by_cat.get(cat, 0) <= budget_amount:
                budgets_met += 1
            else:
                budgets_exceeded += 1

    # Build Report
    report = Text()
    report.append("Monthly Financial Report\n", style="bold underline")
    report.append(f"Total Income: {total_income/100:.2f}\n", style="green")
    report.append(f"Total Expenses: {total_expense/100:.2f}\n", style="red")
    report.append(f"Net Savings: {net_savings/100:.2f}\n\n", style="bold green" if net_savings >= 0 else "bold red")
    
    report.append("Top 5 Expense Categories:\n", style="bold")
    for cat, amount in top_5_expenses:
        report.append(f"- {cat}: {amount/100:.2f}\n")
    
    report.append("\nBudget Performance:\n", style="bold")
    report.append(f"Budgets Met: {budgets_met}\n", style="green")
    report.append(f"Budgets Exceeded: {budgets_exceeded}\n", style="red")

    console.print(Panel(report, title="Financial Summary", border_style="blue"))

def financial_health_score():
    """Calculates and displays a financial health score."""
    console = Console()
    transactions = load_transactions()
    budgets = load_budgets()

    current_month = datetime.datetime.now().month
    current_year = datetime.datetime.now().year

    total_income = 0
    total_expense = 0
    spending_by_cat = {}

    for t in transactions:
        if t['date'].month == current_month and t['date'].year == current_year:
            if t['type'] == 'Income':
                total_income += t['amount']
            else:
                total_expense += t['amount']
                cat = t['category']
                spending_by_cat[cat] = spending_by_cat.get(cat, 0) + t['amount']

    # 1. Savings Rate (50% of score)
    savings_rate = ((total_income - total_expense) / total_income) if total_income > 0 else 0
    savings_score = max(0, min(1, savings_rate / 0.2)) * 50  # Target 20% savings rate

    # 2. Budget Adherence (50% of score)
    budget_adherence_score = 0
    if budgets:
        budgets_met = 0
        for cat, budget_amount in budgets.items():
            if spending_by_cat.get(cat, 0) <= budget_amount:
                budgets_met += 1
        budget_adherence = budgets_met / len(budgets) if budgets else 0
        budget_adherence_score = budget_adherence * 50

    total_score = savings_score + budget_adherence_score
    
    score_text = Text()
    score_text.append("Financial Health Score: ", style="bold")
    
    style = "bold green"
    if total_score < 40:
        style = "bold red"
    elif total_score < 70:
        style = "bold yellow"
        
    score_text.append(f"{total_score:.0f}/100", style=style)
    
    explanation = Text("\nThis score is based on your savings rate and ability to stick to budgets.")
    
    console.print(Panel(Text.assemble(score_text, explanation), title="Your Financial Health", border_style="blue"))
