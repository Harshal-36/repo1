#program to implement basic bank working system by importing file project_bank_import

import project_bank_import as pb

    
while True:
    ch = int(input("Enter your choice :\n1.Check Balance\n2.Deposite\n3.Withdraw\n4.Exit\n"))
    match ch:
        case 4:
            print("Exited..")
            break

        case 1:
            pb.check_amt()

        case 2:
            d_amt=int(input("Enter amount you want to deposit: "))
            pb.deposit(d_amt)
            pb.check_amt()

        case 3:
            w_amt=int(input("Entet amount you want to withdraw: "))
            pb.withdraw(w_amt)
            pb.check_amt()

        case _:
            print("Wrong Choice.. ")

    print()
