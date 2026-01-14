
class miniBank:
    def __init__(self,owner:str,balance:int):
        self.owner = owner
        self.balance = balance
    def deposit(self,amount):
        if amount > 0:
            self.balance += amount
            print("you deposited",amount,"and your total balance is ",self.balance)
        else:
            print("the error was occurred")
    def withdraw(self,amount):
        if amount < self.balance:
            self.balance -= amount
            print("you succesefully withdrew ",amount)
        else:
            print("the withdraw failed")


#so to make a code that will create a user and it will write his deposit and that stuff and maybe include some filke handling


print("welcome to bank")


try:
    name = input("write your name")
    firstDep = int(input("write your first deposit"))

    print("so your name is ",name," and you deposit is ",firstDep)

    x = miniBank(name,firstDep)

    choice = input("choose to withdraw or deposit")

    if choice == "deposit" or "Deposit":
        depositSize = int(input("write how much you will be depositing"))
        x.deposit(depositSize)
    elif choice == "withdraw" or "Withdraw":
        withdrawSize = int(input("write how much you will be withdrawing"))
        x.withdraw(withdrawSize)
    else:
        print("you wrote the wrong thing")

except ValueError:
    print("you entered the wrong type of variable")