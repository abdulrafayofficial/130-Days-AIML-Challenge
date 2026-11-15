import json
import os
from models import BankAccount, SavingsAccount, CurrentAccount

ACCOUNT_TYPES = {
    "BankAccount": BankAccount,
    "SavingsAccount": SavingsAccount,
    "CurrentAccount": CurrentAccount,
}

# File ka path script ki location se banta hai, chahe terminal kahin se bhi chalao
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PATH = os.path.join(BASE_DIR, "data", "accounts.json")


def save_accounts(accounts, filepath=DEFAULT_PATH):
    """Save {account_number: account_object} dict to a JSON file."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    data = [acc.to_dict() for acc in accounts.values()]
    with open(filepath, "w") as f:
        json.dump(data, f, indent=4)


def load_accounts(filepath=DEFAULT_PATH):
    """Load accounts from JSON. Returns {} if file is missing or broken."""
    try:
        with open(filepath, "r") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

    accounts = {}
    for d in data:
        cls = ACCOUNT_TYPES[d["type"]]
        acc = cls.from_dict(d)
        accounts[acc.account_number] = acc
    return accounts


if __name__ == "__main__":
    accounts = {
        "ACC100": BankAccount("ACC100", "Ali", "1234", 1000),
        "ACC200": SavingsAccount("ACC200", "Sara", "1111", 5000),
        "ACC300": CurrentAccount("ACC300", "Nabeel", "2222", 2000),
    }
    accounts["ACC100"].deposit(500)
    accounts["ACC200"].add_interest()
    accounts["ACC300"].withdraw(3000)

    save_accounts(accounts)
    loaded = load_accounts()

    for acc in loaded.values():
        print(repr(acc), len(acc._transactions))
    print(type(loaded["ACC200"]).__name__)