balance = 0
balance1= 0

def deposit(amount):
    global balance
    balance += amount
    return balance

def withdraw(amount):
    global balance
    balance -= amount
    return balance

def deposit1(amount):
    global balance1
    balance1 += amount
    return balance1

def withdraw1(amount):
    global balance1
    balance1 -= amount
    return balance1

print("춘식입금",deposit(1000))
print("춘식출금",withdraw(500))


print("소라입금",deposit1(2000))
print("소라출금",withdraw1(500))

print("춘식계좌",balance)
print("소라계좌",balance1)



class Account:
    def __init__(self):
        self.balance = 0

    def deposit(self,amount):
        self.balance += amount
        return self.balance
    
    def withdraw(self,amount):
        self.balance -= amount
        return self.balance

an = Account()
print(an.deposit(10000))
print(an.withdraw(1000))
print(an.balance)


han = Account()
print(han.deposit(10000))
print(han.withdraw(1000))

