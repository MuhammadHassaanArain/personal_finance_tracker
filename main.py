import questionary
from rich.console import Console
from rich.panel import Panel
from questionary import Separator

from features.transactions.transactions import add_expense, add_income, list_transactions, get_balance
from features.budgets.budgets import set_budget, view_budgets
from features.analytics.analytics import spending_by_category, monthly_financial_report, financial_health_score
from features.smart_assistant.assistant import get_recommendations
from features.data_management.management import data_management_menu

def main():
    """Main function to run the Personal Finance Tracker CLI."""
    console = Console()
    console.print(Panel("[bold green]Welcome to your Personal Finance Tracker![/bold green]\n\nYour all-in-one solution to master your money.", title="Finance Tracker", border_style="green"))

    while True:
        choice = questionary.select(
            "What would you like to do?",
            choices=[
                Separator("--- Transactions ---"),
                "Add Income",
                "Add Expense",
                "List Transactions",
                "View Balance",
                Separator("--- Budgets ---"),
                "Set Budget",
                "View Budgets",
                Separator("--- Analytics & Insights ---"),
                "Spending by Category",
                "Monthly Report",
                "Financial Health Score",
                "Smart Assistant",
                Separator("--- System ---"),
                "Data Management",
                "Exit"
            ]
        ).ask()

        if choice == "Add Expense":
            add_expense()
        elif choice == "Add Income":
            add_income()
        elif choice == "List Transactions":
            filter_choice = questionary.select(
                "Filter transactions:",
                choices=["All", "Last 7 days", "Expenses only", "Income only"]
            ).ask()
            if filter_choice == "Last 7 days":
                list_transactions(filter_days=7)
            elif filter_choice == "Expenses only":
                list_transactions(filter_type="expense")
            elif filter_choice == "Income only":
                list_transactions(filter_type="income")
            else:
                list_transactions()
        elif choice == "View Balance":
            get_balance()
        elif choice == "Set Budget":
            set_budget()
        elif choice == "View Budgets":
            view_budgets()
        elif choice == "Spending by Category":
            spending_by_category()
        elif choice == "Monthly Report":
            monthly_financial_report()
        elif choice == "Financial Health Score":
            financial_health_score()
        elif choice == "Smart Assistant":
            get_recommendations()
        elif choice == "Data Management":
            data_management_menu()
        elif choice == "Exit" or choice is None:
            console.print(Panel("[bold green]Happy tracking! See you next time.[/bold green]", title="Goodbye!", border_style="green"))
            break

if __name__ == "__main__":
    main()  