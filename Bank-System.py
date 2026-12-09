class BankingSystem:
    
    # Attribbutes
    def __init__(self, Fname, Lname, Adress, ID, Sav=0.25, TFSA=0.15):
        self.Fname = Fname
        self.Lname = Lname
        self.Adress = Adress
        self.ID = ID

        self.accounts = {
            "Savings": 0,
            "Cheaque": 0,
            "TFSA": 0
        }

        self.rates = {
            "Savings": Sav,
            "TFSA": TFSA,
            "Cheque": 0
        }

        try:
            with open("balance.txt", "r") as f:
                self.Main_Balance = float(f.read())

        except FileNotFoundError:
            self.Main_Balance = 0
            self.History = []

    def save_balance(self):
        with open("balance.txt", "w") as f:
            f.write(str(self.Main_Balance))

    def Create_Account(self, Account_type):

        if Account_type in self.accounts:
            print(
                f"{self.Fname}, {self.Lname} your {Account_type} account has been created!"
            )

        else:
            print("Invalid Selection!")

  

    def Deposit(self, amount):

        self.History.append(f"Deposited : R{amount}")
        self.Main_Balance += amount
        self.save_balance()

        return f"Main Balance : R{self.Main_Balance}"

    def withdrawal(self, amount):

        if amount > self.Main_Balance:
            return "Insufficient amount!"

        self.Main_Balance -= amount
        self.save_balance()

        self.History.append(
            f"Withdrawn amount: R{amount}"
        )

        return self.Main_Balance

    def transaction(self, account_type, amount):

        if amount > self.Main_Balance:
            return "Insufficient funds!"

        if account_type not in self.accounts:
            return "Invalid Account!"

        self.Main_Balance -= amount
        self.save_balance()

        self.accounts[account_type] += amount

        self.History.append(
            f"Transferred R{amount} to {account_type}"
        )

        return self.accounts[account_type]

    def investment_growth(self, account_type, years):

        if account_type not in self.accounts:
            return "Invalid account!"

        balance = self.accounts[account_type]
        rate = self.rates[account_type]

        future_value = balance * (1 + rate * years)

        return round(future_value, 2)

    def show_accounts(self):

        for account, balance in self.accounts.items():

            print(f"{account}: R{balance}")

    def show_history(self):

        if not self.History:
            return "No transactions yet."

        return "\n".join(self.History)

    def show_mnbalance(self) :
        return f"Bank balance {self.Main_Balance}"

# Object 1
Accnt = BankingSystem(
    "Jonathan Given",
    "Masilela",
    "[2827 bohlulo street]",
    1234567890112
) 

# Object

print("Hi, Welcome to JONATHAN'S BANK")
print("Sign in or Sign up ")
print("Option1 :Create Account \n"
"Option2 :Deposit\n" 
"Option3 :Withdrawal\n" 
"Option4 :Show history\n" 
"Option5 :Transfer to accounts\n" 
"Option6 :Invest into Accounts\n"
"Option7 :Show accounts\n"
"Option8 :Show main balance\n") 

# While loop / How to run code
while True: 

    choices = input("\n Enter your choice : ")

    if choices == "1":

        account = input(
            "\n Enter your choice [Savings, TFSA, Cheaque] : "
        )

        Accnt.Create_Account(account)

    elif choices == "2":

        user = float(
            input("\n Enter your amount : ")
        )

        print(Accnt.Deposit(user))

    elif choices == "3":

        user = float(
            input("\n Enter your amount : ")
        )

        print(Accnt.withdrawal(user))

    elif choices == "4":
        user = input(
        "You want to see History ? : "
                    ).lower()

        if user == "yes":
            print(Accnt.show_history())


        

    elif choices == "5":

        account = input(
            "Choose account [Savings, TFSA, Cheque]: "
        )

        amount = float(
            input("Enter amount: ")
        )

        print(
            Accnt.transaction(
                account,
                amount
            )
        )

    elif choices == "6":

        account = input(
            "Choose account [Savings, TFSA, Cheque]: "
        )

        years = int(
            input("Enter years: ")
        )

        print(
            Accnt.investment_growth(
                account,
                years
            )
        )

    elif choices == "7":

        Accnt.show_accounts()

    elif choices == "8":

        print(
            Accnt.show_mnbalance()
        )

    else:

        print("Invalid option")
