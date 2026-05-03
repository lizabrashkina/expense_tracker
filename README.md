# 💸 Expense Tracker

A lightweight command-line expense tracker written in Python. Log your spending by category, view your total expenditure, and get a breakdown of where your money is going — all from the terminal.

---

## Features

- Add expenses with an amount and category
- View total amount spent across all entries
- View a spending summary broken down by category
- Data persisted to a local text file

---

## Tech Stack

- **Python** — standard library only, no dependencies required

---

## Getting Started

### Usage

1. Clone the repository:

```bash
git clone https://github.com/lizabrashkina/expense-tracker.git
cd expense-tracker
```

2. Run the script:

```bash
python expense_tracker.py
```

3. Follow the prompts in the terminal:

```
What would you like to do (add expense, show total spent, show category summary, or 'no' to exit):
```

### Available Commands

| Command                 | Description                              |
|-------------------------|------------------------------------------|
| `add expense`           | Log a new expense with amount & category |
| `show total spent`      | Display the total of all expenses        |
| `show category summary` | Display spending broken down by category |
| `no`                    | Exit the program                         |

---

## Example Session

```
What would you like to do: add expense
The amount you spent: 12
The category of expense: Food

What would you like to do: add expense
The amount you spent: 40
The category of expense: Transport

What would you like to do: show category summary

Spending summary:
Food: £12.00
Transport: £40.00

What would you like to do: show total spent
Total: £52.00
```

---

## Data Storage

Expenses are saved to `expenses.txt` in the following format:

```
12.0-Food
40.0-Transport
```

> Note: the file is cleared each time the program starts.

---

## Project Structure

```
expense-tracker/
│
├── expense_tracker.py  # Main script
├── expenses.txt        # Generated at runtime
└── README.md
```

---

## License

This project is open source and available under the [MIT License](LICENSE).
