import datetime
from collections import Counter
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from features.transactions.transactions import load_transactions
from features.budgets.budgets import load_budgets

def get_recommendations():
    """
    Runs all smart assistant analyses and returns a list of recommendations.
    """
    console = Console()
    recommendations = []

    recommendations.extend(spending_habit_analysis())
    recommendations.extend(subscription_finder())
    recommendations.extend(savings_opportunity_finder())

    if not recommendations:
        console.print(Panel("[bold green]Looks like you're on track! No specific recommendations at this time.[/bold green]", title="Smart Assistant", border_style="green"))
        return

    report = Text()
    report.append("Your Financial Briefing\n\n", style="bold underline")
    for rec in recommendations:
        report.append(f"• {rec}\n")

    console.print(Panel(report, title="Smart Assistant Recommendations", border_style="blue"))


def spending_habit_analysis():
    """Analyzes spending habits and provides recommendations."""
    transactions = load_transactions()
    recommendations = []
    
    # 1. Find highest spending category in last 30 days
    thirty_days_ago = datetime.datetime.now().date() - datetime.timedelta(days=30)
    spending = {}
    unusual_expenses = []

    for t in transactions:
        if t['type'] == 'Expense' and t['date'] >= thirty_days_ago:
            spending[t['category']] = spending.get(t['category'], 0) + t['amount']
            if t['amount'] > 50000: # Arbitrary threshold for "unusual"
                unusual_expenses.append(t)

    if spending:
        highest_cat = max(spending, key=spending.get)
        recommendations.append(f"Your highest spending category recently is [bold yellow]{highest_cat}[/bold yellow]. Consider setting or reviewing your budget for it.")

    if unusual_expenses:
        for t in unusual_expenses:
            recommendations.append(f"You had a large expense of [bold red]{t['amount']/100:.2f}[/bold red] for '{t['description']}'. Was this a planned purchase?")
            
    return recommendations

def subscription_finder():
    # This is a simplified implementation. A real one would be more robust.
    transactions = load_transactions()
    recommendations = []
    
    potential_subs = Counter(t['description'] for t in transactions if t['type'] == 'Expense')
    
    for desc, count in potential_subs.items():
        if count > 1:
             recommendations.append(f"We've noticed multiple payments for '[bold cyan]{desc}[/bold cyan]'. Is this a recurring subscription you still need?")

    return recommendations

def savings_opportunity_finder():
    transactions = load_transactions()
    budgets = load_budgets()
    recommendations = []

    # 1. High cash flow
    thirty_days_ago = datetime.datetime.now().date() - datetime.timedelta(days=30)
    income = sum(t['amount'] for t in transactions if t['type'] == 'Income' and t['date'] >= thirty_days_ago)
    expenses = sum(t['amount'] for t in transactions if t['type'] == 'Expense' and t['date'] >= thirty_days_ago)

    if income > expenses * 1.5: # If income is 50% > expenses
        recommendations.append("You have a strong positive cash flow. Great job! Consider allocating more to savings or investments.")

    # 2. Unused budget
    if budgets:
        spending = {cat: 0 for cat in budgets.keys()}
        current_month = datetime.datetime.now().month
        current_year = datetime.datetime.now().year
        for t in transactions:
            if t['type'] == 'Expense' and t['date'].month == current_month and t['date'].year == current_year:
                if t['category'] in spending:
                    spending[t['category']] += t['amount']
        
        for cat, budget_amount in budgets.items():
            if spending.get(cat, 0) < budget_amount / 2:
                recommendations.append(f"You've spent very little in your [bold yellow]{cat}[/bold yellow] budget. You could reallocate some of this to savings.")

    return recommendations
