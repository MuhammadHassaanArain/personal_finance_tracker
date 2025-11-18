# Personal Finance Tracker

A professional CLI application for tracking expenses, income, budgets, and generating financial insights.

## Features

- **Transaction Management**: Add, list, and manage income and expense transactions.
- **Budgeting**: Set and view monthly budgets for different spending categories.
- **Financial Analytics**: Get insights into your spending habits with charts and reports.
- **Smart Assistant**: Receive intelligent recommendations to improve your financial health.
- **Data Management**: Export and import your transaction data to/from CSV and JSON.
- **Web Dashboard**: A simple web interface to view and analyze your financial data.

## How to Run

### CLI Application

To run the main command-line interface, use the following command:

```bash
python main.py
```

This will start the interactive CLI, where you can navigate through the various features.

### Web Dashboard

This project also includes a web-based dashboard built with Streamlit to visualize your financial data.

**To run the dashboard, you first need to install Streamlit:**

```bash
pip install streamlit
```

**Then, run the following command:**

```bash
streamlit run dashboard.py
```

This will open a new tab in your web browser with the dashboard interface.

## Project Structure

```
finance-tracker/
├── main.py                    # Entry point for the CLI
├── dashboard.py               # Entry point for the web dashboard
├── database/
│   ├── transactions.txt       # All transactions
│   └── budgets.txt           # Budget allocations
└── features/
    ├── transactions/
    │   └── transactions.py
    ├── budgets/
    │   └── budgets.py
    ├── analytics/
    │   └── analytics.py
    ├── smart_assistant/
    │   └── assistant.py
    └── data_management/
        └── management.py
```
