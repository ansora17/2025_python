class Account:


    def __init__(self,name,amount):
        self.balance = amount
        self.name = name


    # def __init__(self):
    #     self.balance = 10000
    #     self.name = '안소라'


    def deposit(self,amount):
        self.balance += amount
        return self.balance
    
    def withdraw(self,amount):
        self.balance -= amount
        return self.balance
    


an = Account('안소라',10000)

value =an.deposit(1000)
value1 = an.withdraw(2000)
         

print(f'{an.name} 현재잔액은 {value}')
print(f'{an.name} 현재잔액은 {value1}')

# an = Acoount()
# value =an.deposit(1000)
# print(f'현재통장잔액은{an.name} {value}원 입니다.')


class Account1:
    def __init__(self,name,amount=0):

        self.name = name 
        self.__balance = amount

    def deposit(self,amount):
        self.__balance += amount
        return self.__balance
    
    def withdraw(self,amount):
        self.__balance -= amount
        return self.__balance
    
    def get_balance(self):
        return self.__balance

an = Account1('안소라',10000)
an.deposit(1000)
print(f'{an.name} 님의 계좌의 금액은 {an.get_balance()}원 입니다.')
