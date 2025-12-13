# Expense Manager

Small command-line Expense Manager (single-file Python app) for tracking income and expenses and producing simple reports. Stores data in both `transactions.json` and `transactions.csv`.

---

## Table of contents

* [Overview](#overview)
* [Features](#features)
* [Data model](#data-model)
* [Files in repo](#files-in-repo)
* [Requirements](#requirements)
* [Installation](#installation)
* [Usage](#usage)
* [Data formats (examples)](#data-formats-examples)
* [Persistence & backup](#persistence--backup)
* [Testing & manual checks](#testing--manual-checks)
* [Contributing](#contributing)
* [License](#license)

---

## Overview

This is a simple, menu-driven command-line application that helps you record transactions (income and expenses), view them in a table, filter and sort them, and generate a monthly summary with a category breakdown. The program uses a single `Transaction` class and saves data to both JSON and CSV so it is easy to inspect or import into other tools.

## Features

* Create, read, update, delete (CRUD) transactions
* Persist transactions to `transactions.json` and `transactions.csv`
* View all transactions in a formatted table
* Filter by category and/or description
* Sort incomes and expenses by amount
* Monthly summary showing total income, expense and net with category breakdowns
* Basic input validation for dates and numeric values

## Data model

The app uses a `Transaction` class with the following fields:

* `identifier` — short unique id (8 hex characters)
* `t_date` — date of transaction (ISO `YYYY-MM-DD`)
* `amount` — positive for income, negative for expense
* `category` — user-provided category string (case-insensitive in filters)
* `description` — short free-text description

## Files in repo

* `expense_manager.py` — main Python program (single file)
* `transactions.json` — JSON file used for persistence (created at runtime)
* `transactions.csv` — CSV file used for persistence (created at runtime)

> The repository intentionally contains one Python file plus the two data files used at runtime.

## Requirements

* Python 3.8 or later
* No external packages required (uses only Python standard library)

## Installation

1. Clone the repository:

```bash
git clone <your-repo-url>
cd <repo-directory>
```

2. (Optional) Create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # on Windows: .\.venv\Scripts\activate
```

3. Run the program:

```bash
python expense_manager.py
```

## Usage

When you run the program it prints a numbered menu. Enter the number for the action you want (for example `1` to add a transaction). Common workflow:

1. Start program: `python expense_manager.py`
2. Choose `1` to add a transaction. Follow prompts for date, amount, category and description. Type `q` at any prompt to abort.
3. Choose `4` to view saved transactions in a table.
4. Choose `5` to generate the monthly report (income, expense, net and breakdowns).
5. Choose `10` or press `Ctrl+C`/`EOF` to exit — data will be saved automatically to JSON and CSV.

Notes on input:

* Date: must be `YYYY-MM-DD` and must not be in the future or before `2000-01-01`.
* Amount: decimal number (use negative values for expenses, positive for income).
* Category/description: free text. Category matching is case-insensitive.

## Data formats (examples)

**JSON** entries are stored as a list of objects. Example element:

```json
{
  "identifier": "a1b2c3d4",
  "t_date": "2025-12-13",
  "amount": -23.5,
  "category": "groceries",
  "description": "Weekly market"
}
```

**CSV** header and a sample row:

```
identifier,t_date,amount,category,description
f0e1d2c3,2025-12-13,-23.5,groceries,Weekly market
```

You do not need to edit these files manually. If you do, keep the formats above intact.

## Persistence & backup

* The program prefers `transactions.json` when loading. If JSON is missing or empty it falls back to `transactions.csv`.
* Every add/update/delete action saves both files immediately.
* Keep backups by copying the JSON/CSV files to another location if you need to archive older data.

## Testing & manual checks

There are no automated tests included. To verify behavior manually:

* Add a few transactions and confirm both `transactions.json` and `transactions.csv` are updated.
* Try invalid inputs (bad dates, non-numeric amounts, `q` to abort) to confirm validation.
* Update and delete transactions using the identifier and confirm persistence.

## Contributing

Contributions are welcome. Suggested improvements:

* Add unit tests and CI workflow
* Add import/export options for other formats
* Replace plain text menu with a TUI (Text UI) or small GUI

When opening PRs, aim for small, focused changes and include tests when possible.

## License

This project is provided under the MIT License. See `LICENSE` for details.
