import streamlit as st
import pandas as pd
import datetime

from features.transactions.transactions import load_transactions

st.set_page_config(layout="wide")

def main():
    st.title("Personal Finance Dashboard")

    transactions = load_transactions()

    if not transactions:
        st.warning("No transactions found. Please add some transactions using the CLI.")
        return

    # Convert to DataFrame for easier manipulation
    df = pd.DataFrame(transactions)
    df['amount'] = df['amount'] / 100 # Convert cents to dollars
    df['date'] = pd.to_datetime(df['date'])

    # --- Sidebar Filters ---
    st.sidebar.header("Filters")
    
    # Date range filter
    min_date = df['date'].min().date()
    max_date = df['date'].max().date()
    start_date, end_date = st.sidebar.date_input(
        "Select date range:",
        [min_date, max_date],
        min_value=min_date,
        max_value=max_date
    )
    
    # Type filter
    transaction_type = st.sidebar.multiselect(
        "Transaction Type:",
        options=df['type'].unique(),
        default=df['type'].unique()
    )

    # Category filter
    category = st.sidebar.multiselect(
        "Category:",
        options=df['category'].unique(),
        default=df['category'].unique()
    )

    # Apply filters
    filtered_df = df[
        (df['date'].dt.date >= start_date) & 
        (df['date'].dt.date <= end_date) &
        (df['type'].isin(transaction_type)) &
        (df['category'].isin(category))
    ]

    # --- Main Page ---
    
    # Key Metrics
    total_income = filtered_df[filtered_df['type'] == 'Income']['amount'].sum()
    total_expense = filtered_df[filtered_df['type'] == 'Expense']['amount'].sum()
    net_balance = total_income - total_expense


    col1, col2, col3 = st.columns(3)
    col1.metric("Total Income", f"${total_income:,.2f}", delta_color="normal")
    col2.metric("Total Expense", f"${total_expense:,.2f}", delta_color="inverse")
    col3.metric("Net Balance", f"${net_balance:,.2f}", delta=f"{net_balance - (total_income - total_expense):,.2f}")


    # Charts
    st.header("Spending by Category")
    spending_by_cat = filtered_df[filtered_df['type'] == 'Expense'].groupby('category')['amount'].sum()
    st.bar_chart(spending_by_cat)

    st.header("Income vs. Expense Over Time")
    time_series = filtered_df.groupby([filtered_df['date'].dt.to_period("M"), 'type'])['amount'].sum().unstack().fillna(0)
    st.line_chart(time_series)


    # Full Transaction List
    st.header("All Transactions")
    st.dataframe(filtered_df)


if __name__ == "__main__":
    main()
