class Bank():
    def __init__(self, balance):
        self.accounts = balance
        self.len = len(balance)
    
    def transfer(self, account1, account2, money):
        account1 -= 1
        account2 -= 1
        if account1 >= self.len or account2 >= self.len:
            return False
        if self.accounts[account1] < money:
            return False
        self.accounts[account1] -= money
        self.accounts[account2] += money
        return True
    
    def deposit(self, account, money):
        account -= 1
        if account >= self.len:
            return False
        self.accounts[account] += money
        return True
    
    def withdraw(self, account, money):
        account -= 1
        if account >= self.len or money > self.accounts[account]:
            return False
        self.accounts[account] -= money
        return True