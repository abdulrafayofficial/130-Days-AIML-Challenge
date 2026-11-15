from decorators import timer, log_transaction

from exceptions import(
    InsufficientFundsError,
    InvalidAmountError,
    AuthenticationError,
    AccountFrozenError,
)

class BankAccount:
    total_accounts = 0 
    def __init__(self,account_number, holder_name, pin, balance=0):
        self.account_number = account_number
        self.holder_name = holder_name
        self._pin = pin
        self._balance = balance
        self.is_frozen = False
        self._transactions = []
        BankAccount.total_accounts +=1

    @property
    def balance(self):
        return self._balance
        
    @staticmethod
    def validate_amount(amount):
        if amount <= 0:
            raise InvalidAmountError(amount)

    def verify_pin(self,pin):
        if self._pin != pin:
            raise AuthenticationError()
        
    @log_transaction
    def deposit(self,amount):
        if self.is_frozen:
            raise AccountFrozenError(self.account_number)
        self.validate_amount(amount)
        self._balance += amount
        self._transactions.append({
            "type":"deposit",
            "amount": amount,
            "balance_after":self._balance
        })

    @log_transaction
    def withdraw(self,amount):
        if self.is_frozen:
            raise AccountFrozenError(self.account_number)
        self.validate_amount(amount)
        if amount > self._balance:
            raise InsufficientFundsError(self._balance,amount)
        self._balance -= amount
        self._transactions.append({
            "type": "withdraw",
            "amount": amount,
            "balance_after": self._balance
        })


    def to_dict(self):
        return{
            "type":type(self).__name__,
            "account_number": self.account_number,
            "holder_name": self.holder_name,
            "pin": self._pin,
            "balance": self._balance,
            "is_frozen": self.is_frozen,
            "transactions": self._transactions
        }

    @classmethod
    def from_dict(cls,data):
        obj = cls(
            data["account_number"],
            data["holder_name"],
            data["pin"],
            data["balance"],
        )
        obj.is_frozen = data["is_frozen"]
        obj._transactions = data["transactions"]
        return obj


    def __str__(self):
        return f"{self.account_number} | {self.holder_name} | Balance: {self._balance}"

    def __repr__(self):
        return f"BankAccount('{self.account_number}', '{self.holder_name}', balance={self._balance})"
    


class SavingsAccount(BankAccount):
    def __init__(self, account_number, holder_name, pin, balance=0,interest_rate = 0.04):
        super().__init__(account_number, holder_name, pin, balance)
        self.interest_rate = interest_rate
        
    @timer
    def add_interest(self):
        if self.is_frozen:
            raise AccountFrozenError(self.account_number)
        interest = self._balance * self.interest_rate
        self._balance += interest
        self._transactions.append({
            "type": "interest",
            "amount": interest,
            "balance_after": self._balance
        })


    def to_dict(self):
        data = super().to_dict()
        data["interest_rate"] = self.interest_rate
        return data

    @classmethod
    def from_dict(cls, data):
        obj = cls(
            data["account_number"],
            data["holder_name"],
            data["pin"],
            data["balance"],
            data["interest_rate"],
        )
        obj.is_frozen = data["is_frozen"]
        obj._transactions = data["transactions"]
        return obj

    def __repr__(self):
        return f"SavingsAccount('{self.account_number}', '{self.holder_name}', balance={self._balance}, interest_rate={self.interest_rate})"
            

class CurrentAccount(BankAccount):
    def __init__(self, account_number, holder_name, pin, balance=0,overdraft_limit=5000):
        super().__init__(account_number, holder_name, pin, balance)
        self.overdraft_limit = overdraft_limit
        
    @log_transaction
    def withdraw(self, amount):
        if self.is_frozen:
            raise AccountFrozenError(self.account_number)

        self.validate_amount(amount)
        if amount > self._balance + self.overdraft_limit:
            raise InsufficientFundsError(self._balance , amount)
        self._balance -= amount
        self._transactions.append({
            "type": "withdraw",
            "amount": amount,
            "balance_after": self._balance
        })

    
    def to_dict(self):
        data = super().to_dict()
        data["overdraft_limit"] = self.overdraft_limit
        return data

    @classmethod
    def from_dict(cls, data):
        obj = cls(
            data["account_number"],
            data["holder_name"],
            data["pin"],
            data["balance"],
            data["overdraft_limit"],
        )
        obj.is_frozen = data["is_frozen"]
        obj._transactions = data["transactions"]
        return obj

    def __repr__(self):
        return f"CurrentAccount('{self.account_number}', '{self.holder_name}', balance={self._balance}, overdraft_limit={self.overdraft_limit})"
            





#testing:

if __name__ == "__main__":
    acc = BankAccount("ACC123","AbdulRafay","12345",1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc)
    print(repr(acc))
    print(acc.balance)

    try:
        acc.withdraw(9999)
    except Exception as e:
        print(type(e).__name__,e)

    try:
        acc.deposit(-10)
    except Exception as e:
        print(type(e).__name__,e)

    # Inheritance test
    sav =   SavingsAccount('ACC200','AZAN','12345',15000,0.03)
    sav.add_interest()
    print(sav)
    print(repr(sav))

    curr = CurrentAccount('ACC300','Nabeel','12367',20000,5000)
    curr.withdraw(3000)
    print(curr)
    print(repr(curr))

    try:
        curr.withdraw(1000000)
    except Exception as e:
        print(type(e).__name__,e)

    print(isinstance(sav,BankAccount))
    print(BankAccount.total_accounts)
