import questionary
from rich.console import Console
from rich.table import Table
from rich.progress_bar import ProgressBar
import datetime

from features.transactions.transactions import load_transactions

BUDGETS_FILE = "database/budgets.txt"

def load_budgets():
    """Loads budgets from the file."""
    budgets = {}
    try:
        with open(BUDGETS_FILE, "r") as f:
            for line in f:
                category, amount = line.strip().split(',')
                budgets[category] = int(amount)
    except FileNotFoundError:
        return {}
    return budgets

def save_budgets(budgets):
    """Saves budgets to the file."""
    with open(BUDGETS_FILE, "w") as f:
        for category, amount in budgets.items():
            f.write(f"{category},{amount}\n")

def set_budget():
    """Sets a budget for a specific category."""
    console = Console()
    budgets = load_budgets()

    category = questionary.select(
        "Select category to budget:",
        choices=['Food', 'Transport', 'Shopping', 'Bills', 'Entertainment', 'Health', 'Other']
    ).ask()

    if category:
        try:
            amount_str = questionary.text(f"Enter monthly budget for {category}:").ask()
            amount = int(float(amount_str) * 100)  # Store as cents
            if amount < 0:
                console.print("[bold red]Budget amount cannot be negative.[/bold red]")
                return

            budgets[category] = amount
            save_budgets(budgets)
            console.print(f"[bold green]Budget for {category} set to {amount/100:.2f}[/bold green]")

        except (ValueError, TypeError):
            console.print("[bold red]Invalid amount. Please enter a valid number.[/bold red]")

def view_budgets():
    """Displays all budgets with spending details."""
    console = Console()
    budgets = load_budgets()
    transactions = load_transactions()

    if not budgets:
        console.print("[bold yellow]No budgets set. Please set a budget first.[/bold yellow]")
        return

    # Calculate spending per category for the current month
    spending = {}
    current_month = datetime.datetime.now().month
    current_year = datetime.datetime.now().year

    for t in transactions:
        if t['type'] == 'Expense' and t['date'].month == current_month and t['date'].year == current_year:
            category = t['category']
            if category in spending:
                spending[category] += t['amount']
            else:
                spending[category] = t['amount']

    table = Table(title="Budget Status")
    table.add_column("Category", style="cyan")
    table.add_column("Budgeted", justify="right", style="green")
    table.add_column("Spent", justify="right", style="red")
    table.add_column("Remaining", justify="right")
    table.add_column("Spending Progress", width=30)

    for category, budget_amount in budgets.items():
        spent_amount = spending.get(category, 0)
        remaining_amount = budget_amount - spent_amount
        
        spent_display = f"{spent_amount / 100:.2f}"
        budget_display = f"{budget_amount / 100:.2f}"
        remaining_display = f"{remaining_amount / 100:.2f}"

        progress = spent_amount / budget_amount if budget_amount > 0 else 0
        progress_bar = ProgressBar(total=100, completed=progress * 100, width=20)

        style = "green"
        if progress > 0.9:
            style = "yellow"
        if progress > 1.0:
            style = "red"
            
        remaining_style = "bold green" if remaining_amount >=0 else "bold red"

        table.add_row(
            category,
            budget_display,
            spent_display,
            f"[{remaining_style}]{remaining_display}[/{remaining_style}]",
            progress_bar,
            style=style
        )

    console.print(table)
