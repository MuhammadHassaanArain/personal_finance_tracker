# Day 3: Budget Management

## Goal
Implement category-based budgeting to help users track their spending against their goals.

## Learning Focus
- Data persistence for budgets
- Working with categories
- Calculating spending vs. budget
- Displaying progress and alerts

## Fintech Concepts
- **Budget**: A plan for how to spend your money.
- **Budgeting Period**: The timeframe for the budget (e.g., monthly).
- **Spending Variance**: The difference between budgeted and actual spending.

## Features to Build

### 1. Set Budget
Flow:
1. Ask for the category to budget (Food, Transport, Shopping, etc.).
2. Ask for the monthly budget amount for that category.
3. Save the budget to `database/budgets.txt`.
4. A user should be able to update an existing budget.

### 2. View Budgets
Display:
- Show all set budgets in a Rich table.
- Columns: Category, Budgeted Amount, Spent Amount, Remaining Amount.
- Use progress bars to visualize spending.
- Colors: Green for under budget, yellow for approaching, red for over budget.

### 3. Budget Alerts
Logic:
- When viewing budgets, if spending for a category is > 90% of the budget, show a warning.
- If spending is > 100%, show a critical alert.

## Success Criteria

✅ Can set a budget for any expense category.
✅ Can view all budgets with spending details.
✅ Progress bars show spending visually.
✅ Alerts are shown for over-spending.
✅ Budgets are saved and loaded correctly.