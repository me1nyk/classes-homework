class BankAccount:
    """
    Represents a bank account. In addition to deposit/withdraw, this
    version has a transfer(other_account, amount) method that moves
    money from THIS account to ANOTHER BankAccount object - modifying
    the state of BOTH objects in one method call.

    Example:
    acc1 = BankAccount("Alice", 100)
    acc2 = BankAccount("Bob", 50)
    acc1.transfer(acc2, 30)
    acc1.balance  -> 70
    acc2.balance  -> 80
    The transfer method returns:
    "Transferred $30 from Alice to Bob"
    """

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        return self.balance + amount

    def withdraw(self, amount):
        return self.balance - amount

    def transfer(self, other_account, amount):
        self.balance -= amount
        other_account.balance += amount
        return f'Transferred ${amount} from {self.owner} to {other_account.owner}'
