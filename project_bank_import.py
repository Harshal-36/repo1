#pogram to contain fuctions of bank system which imported to project_bank file
balance = 0

def check_amt():
    global balance
    print("your current balance is",balance)

def deposit(d_amt):
    global balance
    balance+=d_amt
    print(d_amt,"Rs is deposited")

def withdraw(w_amt):
    global balance
    if w_amt > balance:
        print("Insufficient amount..")

    else:
        balance-=w_amt
        print(w_amt,"Rs is withdrawn")
