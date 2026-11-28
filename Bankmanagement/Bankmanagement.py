accounts={}
def create_account():
    print("/n---CREATE ACCOUNT---")
    name=input("Enter customer name:").strip()
    account_number=input("Enter account number").strip()
    if name=="":
        print("Name cannot be Empty ")
        return
    if account_number=="":
        print("Account number cannot be Empty")
        return
    if account_number in accounts:
        print("Account number already exists")
        return
    try:
        amount=float(input("Enter initial deposit :"))
    except ValueError:
        print("Please enter a valid amount")
        return
    if amount<0:
        print("Amount cannot be negative ")
        return
    accounts[account_number]={
        "name":name,
        "balance":amount
    }
    print("/n Account created Successfully")
    print("Account Holder:",name)
    print("Account number:",account_number)
    print("Initial balance:",amount)

def check_balance():
    print("/n---Check balance---")
    account_number=input("Enter account number:").strip()
    if account_number in accounts:
        balance=accounts[account_number]["balance"]
        print("Available Balance:",balance)
    else:
        print("Account not found") 
    
def deposit_money():
    print("/n---Deposit Money---")
    account_number=input("Enter account Number:").strip()
    if account_number in accounts:
        try:
            amount=float(input("Enter deposit Money:"))
        except ValueError:
            print("Please Enter valid no")
            return
        if amount<=0:
            print("amount must be greater then zero")
            return
        accounts[account_number]["balance"]+=amount
        print("Money deposit successfully")
        print("New balance:",accounts[account_number]["balance"])
        
    else:
        print("Account Not found")
    
def withdraw_money():
    print("/n Withdraw Money")
    account_number=input("Enter account Number:").strip()
    if account_number in accounts:
        try:
            amount=float(input("Enter withdraw amount"))
        except ValueError:
            print("please enter a valid number")
            return
        balance=accounts[account_number]["balance"]
        if amount<=0:
            print("amount must be greater then Zero")
        elif amount>balance:
            print("Insufficient balance")
        else:
            accounts[account_number]["balance"]-=amount
            print("Money withdraw successfully")
            print("Remaining balance: ",accounts[account_number]["balance"])
    else:
        print("Account Not Found")
        
def account_details():
    print("/n Account details")
    account_number=input("Enter Account number:").strip()
    if account_number in accounts:
        print("Account holder:",accounts[account_number]["name"])
        print("Account number",account_number)
        print("Balance",accounts[account_number]["balance"])
    else:
        print("Account not found!")


def show_all_accounts():
    print("All Accounts")
    if len(accounts)==0:
        print("/n No Account Available!")
    else:
        for account_number,details in accounts.items():
            print("/n Amount number ",account_number)
            print("Name:",details["name"])
            print("Balance",details["balance"])
while True:
        print("/n ----------------------------")
        print("BANK MANAGEMENT SYSTEM")
        print("--------------------------------")
        print("1.Create Account")
        print("2.Check Balance")
        print("3.Deposit Money")
        print("4.Withdraw Money") 
        print("5.Account details")
        print("6.Show All Accounts")
        print("7.Exit")
        
        choice=int(input("Enter Your Choice"))
        if choice==1:
            create_account()
        elif choice==2:
            check_balance()
        elif choice==3:
            deposit_money()
        elif choice==4:
            withdraw_money()
        elif choice==5:
            account_details()
        elif choice==6:
            show_all_accounts()
        elif choice==7:
            print("Thankyou for using our bank")
            break
        else:
            print("Invalid Choice! Please Try Again")              
                   