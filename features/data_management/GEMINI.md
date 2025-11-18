# Day 6: Data Management

## Goal
Give users control over their data by allowing them to export and import it.

## Learning Focus
- Working with file formats (CSV, JSON)
- Data serialization and deserialization
- User-friendly file path handling

## Fintech Concepts
- **Data Portability**: The ability for users to move their data from one service to another.
- **Backup & Restore**: Creating a copy of data and being able to restore it later.

## Features to Build

### 1. Export Data
- Allow users to export all their transactions to either CSV or JSON format.
- Prompt for a file path to save the exported file.
- The exported file should be easy to read and well-structured.

### 2. Import Data
- Allow users to import transactions from a CSV or JSON file.
- The import should be **additive** (it should not overwrite existing data).
- The import process should be robust enough to handle potential errors in the file format.
- A backup of the current `transactions.txt` should be made before importing.

### 3. Data Management Menu
- A submenu in the main CLI to group these features.
- Options: "Export Transactions", "Import Transactions", "Back".

## Success Criteria

✅ Can export all transactions to a CSV file.
✅ Can export all transactions to a JSON file.
✅ Can import transactions from a CSV file, appending to existing data.
✅ Can import transactions from a JSON file, appending to existing data.
✅ The import process includes a backup step.
✅ The features are grouped under a clear submenu.
