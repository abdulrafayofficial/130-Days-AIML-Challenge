from models import BankAccount, SavingsAccount, CurrentAccount
from storage import save_accounts, load_accounts
from exceptions import BankError, AccountNotFoundError, DuplicateAccountError
from generators import transaction_history, format_transactions


def get_account(accounts, acc_no):
    """Return account if it exists, else raise AccountNotFoundError."""
    if acc_no not in accounts:
        raise AccountNotFoundError(acc_no)
    return accounts[acc_no]


def create_account(accounts):
    """Ask user for details and create a new account."""
    acc_no = input("Account number: ").strip()
    if acc_no in accounts:
        raise DuplicateAccountError(acc_no)

    name = input("Holder name: ").strip()
    pin = input("PIN: ").strip()
    print("Type: 1=Basic, 2=Savings, 3=Current")
    acc_type = input("Choose type: ").strip()
    balance = float(input("Opening balance: "))

   

    if acc_type == "1":
        acc = BankAccount(acc_no, name, pin, balance)
    elif acc_type == "2":
        acc = SavingsAccount(acc_no, name, pin, balance)
    elif acc_type == "3":
        acc = CurrentAccount(acc_no, name, pin, balance)
    else:
        print("Invalid account type.")
        return

    accounts[acc_no] = acc
    print(f"Account created: {acc}")


def deposit_money(accounts):
    acc = get_account(accounts, input("Account number: ").strip())
    amount = float(input("Amount to deposit: "))
    acc.deposit(amount)
    print(f"Deposited {amount}. New balance: {acc.balance}")


def withdraw_money(accounts):
    acc = get_account(accounts, input("Account number: ").strip())
    pin = input("PIN: ").strip()
    acc.verify_pin(pin)
    amount = float(input("Amount to withdraw: "))
    acc.withdraw(amount)
    print(f"Withdrew {amount}. New balance: {acc.balance}")


def show_account(accounts):
    acc = get_account(accounts, input("Account number: ").strip())
    print(acc)
    print(repr(acc))


def show_history(accounts):
    acc = get_account(accounts, input("Account number: ").strip())
    print(f"--- History for {acc.account_number} ---")
    found = False
    for line in format_transactions(transaction_history(acc)):
        print(line)
        found = True
    if not found:
        print("No transactions yet.")


def show_menu():
    print("\n===== BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Show Account")
    print("5. Transaction History")
    print("6. Exit")


def main():
    accounts = load_accounts()
    BankAccount.total_accounts = len(accounts)

    while True:
        show_menu()
        choice = input("Choose (1-6): ").strip()

        try:
            if choice == "1":
                create_account(accounts)
            elif choice == "6":
                save_accounts(accounts)
                print("Data saved. Goodbye!")
                break
            elif choice == "2":
                deposit_money(accounts)
            elif choice == "3":
                withdraw_money(accounts)
            elif choice == "4":
                show_account(accounts)
            elif choice == "5":
                show_history(accounts)
            else:
                print("Invalid choice, try again.")
        except BankError as e:
            print(f"Error: {e}")
        except ValueError:
            print("Error: please enter a valid number.")


if __name__ == "__main__":
    main()