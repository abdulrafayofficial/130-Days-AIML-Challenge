from models import BankAccount, SavingsAccount, CurrentAccount


def transaction_history(account):
    """Yield each transaction of an account one by one (lazy)."""
    for tx in account._transactions:
        yield tx


def filter_transactions(transactions, tx_type=None, min_amount=0):
    """Yield only transactions matching type and minimum amount."""
    for tx in transactions:
        if tx_type is not None and tx["type"] != tx_type:
            continue
        if tx["amount"] < min_amount:
            continue
        yield tx


def format_transactions(transactions):
    """Yield each transaction as a formatted string."""
    for i, tx in enumerate(transactions, start=1):
        yield (
            f"#{i} | {tx['type']:<8} | {tx['amount']} "
            f"| Balance: {tx['balance_after']}"
        )


def total_deposited(account):
    """Sum of all deposits using a generator expression."""
    return sum(t["amount"] for t in account._transactions if t["type"] == "deposit")


if __name__ == "__main__":
    acc = BankAccount("ACC100", "Ali", "1234", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    acc.deposit(1000)
    acc.withdraw(50)

    print("--- All ---")
    for line in format_transactions(transaction_history(acc)):
        print(line)

    print("--- Deposits >= 1000 ---")
    pipeline = format_transactions(
        filter_transactions(transaction_history(acc), tx_type="deposit", min_amount=1000)
    )
    for line in pipeline:
        print(line)

    print("Total deposited:", total_deposited(acc))

    gen = transaction_history(acc)
    print(type(gen))
    print(next(gen))