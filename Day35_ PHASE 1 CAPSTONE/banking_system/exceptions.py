class BankError(Exception):
    """Base Class for all banking errors."""

class InsufficientFundsError(BankError):
    """Raised when balance is less than requested amount."""
    def __init__(self,balance,amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"Insufficient funds: balance {self.balance}, requested {self.amount}")
    

class InvalidAmountError(BankError):
    """Raised when the amount is 0 or negative. """
    def __init__(self,amount):
        self.amount = amount
        super().__init__(f"Invalid Amount: {self.amount}. Amount must be positive.")
            

class AccountNotFoundError(BankError):
    """When Account Number is not found."""
    def __init__(self,account_number):
        self.account_number = account_number
        super().__init__(f"Account: {account_number} Not Found")


class DuplicateAccountError(BankError):
    """When the account already exist."""
    def __init__(self,account_number):
        self.account_number = account_number
        super().__init__(f"Account: {account_number} already exist!")

class AuthenticationError(BankError):
    """When wrong pin is entered"""
    def __init__(self,message= "Incorrect Pin"):     
        super().__init__(message)


class AccountFrozenError(BankError):
    """When Transaction is from the frozen account"""
    def __init__(self,account_number):
        self.account_number = account_number
        super().__init__(f"Account: {self.account_number} is Frozen.")

        

if __name__ == "__main__":
    tests = [
        InsufficientFundsError(500,800),
        InvalidAmountError(-50),
        AccountNotFoundError('ACC123'),
        DuplicateAccountError('ACC123'),
        AuthenticationError(),
        AccountFrozenError('ACC123'),
    ]

    for err in tests:
        try:
            raise err
        except BankError as e:
            print(f"{type(e).__name__} : {e}")

