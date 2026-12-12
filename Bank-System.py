class BankingSystem:

    # Attributes
    def __init__(self, Fname, Lname, Adress, ID, Sav=0.25, TFSA=0.15):
        self.Fname = Fname
        self.Lname = Lname
        self.Adress = Adress
        self.ID = ID

        self.accounts = {}

        self.rates = {
            "Savings": Sav,
            "TFSA": TFSA,
            "Cheque": 0
        }

        self.History = []

        try:
            with open("balance.txt", "r") as f:
                self.Main_Balance = float(f.read())

        except FileNotFoundError:
            self.Main_Balance = 0

    def save_balance(self):
        with open("balance.txt", "w") as f:
            f.write(str(self.Main_Balance))

    def save_history(self, message):
        with open("history.txt", "a") as f:
            f.write(message + "\n")

    def Accounts_Opened(self):
        with open("Account_opened.txt", "w") as f:
            f.write(str(self.accounts))

    def Create_Account(self, account_type):
        VALID_CHOICES = ["Savings", "TFSA", "Cheque"]

        if account_type not in VALID_CHOICES:
            return "Invalid account type"

        if account_type in self.accounts:
            return "Account already exists!"

        self.accounts[account_type] = 0
        self.Accounts_Opened()

        return f"{account_type} created!"

    def created_accnt(self):
        return f"Current Accounts : {self.accounts}"

    def Deposit(self, amount):

        self.Main_Balance += amount

        record = f"Deposited : R{amount}"

        self.History.append(record)

        self.save_history(record)

        self.save_balance()

        return f"Main Balance : R{self.Main_Balance}"

    def withdrawal(self, amount):

        if amount > self.Main_Balance:
            return "Insufficient amount!"

        self.Main_Balance -= amount

        record = f"Withdrawn amount: R{amount}"

        self.History.append(record)

        self.save_history(record)

        self.save_balance()

        return f"Main Balance : R{self.Main_Balance}"

    def transaction(self, account_type, amount):

        if amount > self.Main_Balance:
            return "Insufficient funds!"

        if account_type not in self.accounts:
            return "Account doesn't exist!"

        self.Main_Balance -= amount

        self.accounts[account_type] += amount

        record = (
            f"Transferred R{amount} to {account_type}. "
            f"New account balance: R{self.accounts[account_type]}"
        )

        self.History.append(record)

        self.save_history(record)

        self.save_balance()

        return self.accounts[account_type]

    def investment_growth(self, account_type, years):

        if account_type not in self.accounts:
            return "Invalid account!"

        balance = self.accounts[account_type]

        rate = self.rates[account_type]

        future_value = balance * (1 + rate * years)

        record = (
            f"Investment calculated for {account_type} "
            f"over {years} years"
        )

        self.History.append(record)

        self.save_history(record)

        return round(future_value, 2)

    def show_accounts(self):

        if not self.accounts:
            return "No accounts created."

        result = ""

        for account, balance in self.accounts.items():
            result += f"{account}: R{balance}\n"

        return result

    def show_history(self):

        try:
            with open("history.txt", "r") as f:
                return f.read()

        except FileNotFoundError:
            return "No transactions yet."

    def show_mnbalance(self):
        return f"Bank balance: R{self.Main_Balance}"


# Object 1
Accnt = BankingSystem(
    "Jonathan Given",
    "Masilela",
    "[2827 bohlulo street]",
    1234567890112
)

print("Hi, Welcome to JONATHAN'S BANK")
print("Sign in or Sign up")

print(
    "Option1 :Create Account\n"
    "Option2 :Deposit\n"
    "Option3 :Withdrawal\n"
    "Option4 :Show history\n"
    "Option5 :Transfer to accounts\n"
    "Option6 :Invest into Accounts\n"
    "Option7 :Show accounts\n"
    "Option8 :Show main balance\n"
    "Option9 :Show created accounts\n"
)

while True:

    choices = input("\nEnter your choice : ")

    if choices == "1":

        account = input(
            "\nEnter your choice [Savings, TFSA, Cheque] : "
        )

        print(Accnt.Create_Account(account))

    elif choices == "2":

        user = float(
            input("\nEnter your amount : ")
        )

        print(Accnt.Deposit(user))

    elif choices == "3":

        user = float(
            input("\nEnter your amount : ")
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

        if account not in Accnt.accounts:
            print("Create an account first!")
            continue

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

        print(Accnt.show_accounts())

    elif choices == "8":

        print(
            Accnt.show_mnbalance()
        )

    elif choices == "9":

        print(
            Accnt.created_accnt()
        )

    else:

        print("Invalid option")
