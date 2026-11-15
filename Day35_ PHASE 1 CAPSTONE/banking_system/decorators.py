import functools
import time
from exceptions import AuthenticationError


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"[TIMER] {func.__name__} took {end - start:.4f}s")
        return result
    return wrapper


def log_transaction(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        print(f"[LOG] {func.__name__} called on {self.account_number} with args={args}")
        try:
            result = func(self, *args, **kwargs)
            print(f"[LOG] {func.__name__} SUCCESS")
            return result
        except Exception as e:
            print(f"[LOG] {func.__name__} FAILED: {e}")
            raise
    return wrapper


def require_auth(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        pin = kwargs.pop("pin", None)
        if pin is None:
            raise AuthenticationError("PIN required")
        self.verify_pin(pin)
        return func(self, *args, **kwargs)
    return wrapper


# Test Block
if __name__ == "__main__":
    class FakeAccount:
        account_number = "ACC999"

        def verify_pin(self, pin):
            if pin != "1234":
                raise AuthenticationError("Invalid PIN")

        @timer
        @log_transaction
        @require_auth
        def withdraw(self, amount):
            if amount > 1000:
                raise ValueError("Too much!")
            return amount

    acc = FakeAccount()
    print(acc.withdraw(500, pin="1234"))

    for kwargs in [{}, {"pin": "0000"}]:
        try:
            acc.withdraw(500, **kwargs)
        except Exception as e:
            print(type(e).__name__, e)

    try:
        acc.withdraw(5000, pin="1234")
    except ValueError as e:
        print("ValueError:", e)

    print(acc.withdraw.__name__)