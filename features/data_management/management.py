import csv
import json
import shutil
import questionary
from rich.console import Console

from features.transactions.transactions import load_transactions, save_transaction

def data_management_menu():
    """Displays the data management submenu."""
    console = Console()
    while True:
        choice = questionary.select(
            "Data Management",
            choices=["Export Transactions", "Import Transactions", "Back"]
        ).ask()

        if choice == "Export Transactions":
            export_transactions()
        elif choice == "Import Transactions":
            import_transactions()
        elif choice == "Back" or choice is None:
            break

def export_transactions():
    """Exports all transactions to a CSV or JSON file."""
    console = Console()
    transactions = load_transactions()

    if not transactions:
        console.print("[bold yellow]No transactions to export.[/bold yellow]")
        return

    format_choice = questionary.select(
        "Select export format:",
        choices=["CSV", "JSON"]
    ).ask()

    if format_choice:
        file_path = questionary.text("Enter file path to save export:").ask()
        if not file_path:
            console.print("[bold red]Export cancelled.[/bold red]")
            return

        try:
            if format_choice == "CSV":
                with open(file_path, 'w', newline='') as f:
                    writer = csv.DictWriter(f, fieldnames=transactions[0].keys())
                    writer.writeheader()
                    # Convert date objects to strings for CSV
                    for t in transactions:
                        t['date'] = str(t['date'])
                    writer.writerows(transactions)
            elif format_choice == "JSON":
                with open(file_path, 'w') as f:
                    # Convert date objects to strings for JSON
                    for t in transactions:
                        t['date'] = str(t['date'])
                    json.dump(transactions, f, indent=4)
            
            console.print(f"[bold green]Successfully exported data to {file_path}[/bold green]")

        except Exception as e:
            console.print(f"[bold red]An error occurred: {e}[/bold red]")

def import_transactions():
    """Imports transactions from a CSV or JSON file."""
    console = Console()
    
    file_path = questionary.text("Enter file path to import data from:").ask()
    if not file_path:
        console.print("[bold red]Import cancelled.[/bold red]")
        return

    try:
        # Backup current transactions
        shutil.copyfile("database/transactions.txt", "database/transactions.txt.bak")
        console.print("[bold yellow]Created a backup of your current transactions at 'database/transactions.txt.bak'[/bold yellow]")

        new_transactions = []
        if file_path.endswith('.csv'):
            with open(file_path, 'r') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    row['amount'] = int(row['amount'])
                    new_transactions.append(row)
        elif file_path.endswith('.json'):
            with open(file_path, 'r') as f:
                new_transactions = json.load(f)
        else:
            console.print("[bold red]Unsupported file format. Please use .csv or .json[/bold red]")
            return

        for t in new_transactions:
            save_transaction(t)
            
        console.print(f"[bold green]Successfully imported {len(new_transactions)} transactions.[/bold green]")

    except FileNotFoundError:
        console.print("[bold red]File not found at the specified path.[/bold red]")
    except Exception as e:
        console.print(f"[bold red]An error occurred during import: {e}[/bold red]")
        # Here you might want to restore the backup
        shutil.copyfile("database/transactions.txt.bak", "database/transactions.txt")
        console.print("[bold yellow]Restored transactions from backup.[/bold yellow]")
