import datetime
import questionary
from rich.console import Console
from rich.table import Table

# In-memory storage for transactions (for now)
transactions = []
TRANSACTIONS_FILE = "database/transactions.txt"

def save_transaction(transaction):
    """Saves a transaction to the file."""
    with open(TRANSACTIONS_FILE, "a") as f:
        f.write(f"{transaction['date']},{transaction['type']},{transaction['category']},{transaction['description']},{transaction['amount']}\n")

def add_expense():
    """Adds an expense transaction."""
    console = Console()
    try:
        amount_str = questionary.text("Enter expense amount:").ask()
        amount = int(float(amount_str) * 100)  # Store as cents
        if amount <= 0:
            console.print("[bold red]Amount must be positive.[/bold red]")
            return

        category = questionary.select(
            "Select expense category:",
            choices=['Food', 'Transport', 'Shopping', 'Bills', 'Entertainment', 'Health', 'Other']
        ).ask()
        description = questionary.text("Enter a description:").ask()
        date_str = questionary.text("Enter date (YYYY-MM-DD) or leave empty for today:").ask()

        date = datetime.datetime.now().date()
        if date_str:
            try:
                date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
            except ValueError:
                console.print("[bold red]Invalid date format. Using today's date.[/bold red]")

        transaction = {
            "date": date,
            "type": "Expense",
            "category": category,
            "description": description,
            "amount": amount
        }
        save_transaction(transaction)
        console.print("[bold green]Expense added successfully![/bold green]")

    except (ValueError, TypeError):
        console.print("[bold red]Invalid amount. Please enter a valid number.[/bold red]")


def add_income():
    """Adds an income transaction."""
    console = Console()
    try:
        amount_str = questionary.text("Enter income amount:").ask()
        amount = int(float(amount_str) * 100)  # Store as cents
        if amount <= 0:
            console.print("[bold red]Amount must be positive.[/bold red]")
            return

        category = questionary.select(
            "Select income source:",
            choices=['Salary', 'Freelance', 'Business', 'Investment', 'Gift', 'Other']
        ).ask()
        description = questionary.text("Enter a description:").ask()
        date_str = questionary.text("Enter date (YYYY-MM-DD) or leave empty for today:").ask()

        date = datetime.datetime.now().date()
        if date_str:
            try:
                date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
            except ValueError:
                console.print("[bold red]Invalid date format. Using today's date.[/bold red]")

        transaction = {
            "date": date,
            "type": "Income",
            "category": category,
            "description": description,
            "amount": amount
        }
        save_transaction(transaction)
        console.print("[bold green]Income added successfully![/bold green]")

    except (ValueError, TypeError):
        console.print("[bold red]Invalid amount. Please enter a valid number.[/bold red]")

def load_transactions():
    """Loads transactions from the file."""
    transactions = []
    try:
        with open(TRANSACTIONS_FILE, "r") as f:
            for line in f:
                parts = line.strip().split(',')
                transactions.append({
                    "date": datetime.datetime.strptime(parts[0], "%Y-%m-%d").date(),
                    "type": parts[1],
                    "category": parts[2],
                    "description": parts[3],
                    "amount": int(parts[4])
                })
    except FileNotFoundError:
        return []
    return transactions

def list_transactions(filter_days=None, filter_type=None):
    """Lists all transactions."""
    console = Console()
    transactions = load_transactions()

    if filter_days:
        cutoff_date = datetime.datetime.now().date() - datetime.timedelta(days=int(filter_days))
        transactions = [t for t in transactions if t['date'] >= cutoff_date]

    if filter_type:
        transactions = [t for t in transactions if t['type'].lower() == filter_type.lower()]

    transactions.sort(key=lambda x: x['date'], reverse=True)

    table = Table(title="Transactions")
    table.add_column("Date", style="cyan")
    table.add_column("Type", style="magenta")
    table.add_column("Category", style="yellow")
    table.add_column("Description", style="blue")
    table.add_column("Amount", justify="right", style="green")

    for t in transactions:
        amount_display = f"{t['amount'] / 100:.2f}"
        style = "green" if t['type'] == 'Income' else "red"
        table.add_row(
            str(t['date']),
            t['type'],
            t['category'],
            t['description'],
            amount_display,
            style=style
        )

    console.print(table)

def get_balance():
    """Calculates and displays the current balance."""
    console = Console()
    transactions = load_transactions()
    
    current_month = datetime.datetime.now().month
    current_year = datetime.datetime.now().year

    total_income = 0
    total_expense = 0

    for t in transactions:
        if t['date'].month == current_month and t['date'].year == current_year:
            if t['type'] == 'Income':
                total_income += t['amount']
            else:
                total_expense += t['amount']

    balance = total_income - total_expense

    console.print(f"Total Income: [bold green]{total_income / 100:.2f}[/bold green]")
    console.print(f"Total Expense: [bold red]{total_expense / 100:.2f}[/bold red]")
    
    balance_style = "bold green" if balance >= 0 else "bold red"
    console.print(f"Balance: [{balance_style}]{balance / 100:.2f}[/{balance_style}]")
