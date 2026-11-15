# 🏦 Banking CLI System

A command-line banking application built in pure Python as the **Phase 1 Capstone** of my 130-day AI/ML roadmap. It uses object-oriented design, JSON persistence, decorators, generators, and custom exceptions.

## ✨ Features

- **3 account types**: Basic, Savings (with interest), Current (with overdraft)
- Create accounts, deposit, withdraw, view account details
- **Transaction history** using lazy generator pipelines
- **PIN verification** for withdrawals
- **JSON persistence**: data is saved on exit and loaded on startup
- **Custom exceptions** for clean, meaningful error handling
- **Decorators** for logging and timing operations

## 📁 Folder Structure

```
banking_system/
├── main.py              # CLI menu (entry point)
├── models.py            # Account classes (OOP)
├── exceptions.py        # Custom exceptions
├── decorators.py        # @timer, @log_transaction, @require_auth
├── storage.py           # JSON save/load
├── generators.py        # Transaction history generators
├── data/
│   └── accounts.json    # Saved accounts
└── README.md
```

## ▶️ How to Run

```bash
cd banking_system
python main.py
```

Requires Python 3.8+. No external libraries needed.

## 🖥 Menu

```
1. Create Account
2. Deposit
3. Withdraw
4. Show Account
5. Transaction History
6. Exit (saves data)
```

## 🧠 Concepts Used

| Concept | Where |
|---|---|
| Inheritance & `super()` | `SavingsAccount`, `CurrentAccount` extend `BankAccount` |
| `@property` | Read-only `balance` |
| `@staticmethod` | `validate_amount()` |
| `@classmethod` | `from_dict()` for loading from JSON |
| Dunder methods | `__str__`, `__repr__` |
| Custom exceptions | `BankError` hierarchy (6 exceptions) |
| Decorators | `@log_transaction`, `@timer`, `@require_auth` |
| Generators | `transaction_history`, `filter_transactions`, `format_transactions` |
| File I/O | JSON save/load with error handling |

## 🔮 Future Improvements

- Use `Decimal` instead of `float` for money
- Hash PINs instead of storing them as plain text
- Add transfer between accounts
- Add unit tests

## 👤 Author

ABDUL RAFAY | Day 35 of 130-Day AI/ML Challenge