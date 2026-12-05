from datetime import datetime
# declaring for number of attempts for wrong passwords.....
attempts = 3

accounts = {
    123456789: {"pin": 1234, "balance": 5000},
    987654321: {"pin": 4321, "balance": 10000}
}

minimum_balance = 2000
transactions = []

print("Account should contain at least minimum balance of 2,000")
print("====== ATM starting =======")
#defining the function as atm to make work easier than usual 
def atm(account):
    while True:
        print("======== choose accordingly =======")
        print("==1. Check balance")
        print("==2. Deposit")
        print("==3. Withdraw")
        print("==4. Exit")
        print("==5. Change password or PIN")
        print("==6. View transaction details")

        try:
            user = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter numbers only")
            continue

        if user == 1:
            print("Your current balance is:", account["balance"])

        elif user == 2:
            try:
                deposit_amount = int(input("==== Enter amount to deposit: "))
            except ValueError:
                print("Please enter a valid amount")
                continue

            if deposit_amount > 0:
                account["balance"] += deposit_amount
                timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                print("Your current balance is:", account["balance"])
                transactions.append(
                    f"{timestamp}|Deposited amount ₹{deposit_amount}|Current balance ₹{account['balance']}"
                )
            else:
                print("Please enter a correct amount to deposit")

        elif user == 3:
            try:
                withdrawal_amount = int(input("==== Enter amount to withdraw: "))
            except ValueError:
                print("Please enter a valid amount")
                continue

            if withdrawal_amount <= 0:
                print("Please enter a correct withdrawal amount")
            elif account["balance"] - withdrawal_amount < minimum_balance:
                print("The account balance should be greater than 2,000")
                print("Insufficient balance")
            else:
                account["balance"] -= withdrawal_amount
                timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                transactions.append(
                    f"{timestamp}|Withdrawn amount ₹{withdrawal_amount}|Current balance ₹{account['balance']}"
                )
                print("Your current balance is:", account["balance"])

        elif user == 4:
            print("THANK YOU for using OUR ATM")
            print("Do you want to check for another account? (yes/no)")
            p=input().lower()
            if p=="no":
                 print ("Thank you for using our ATM. Goodbye!")
                 break
            else:
                continue
          
        elif user == 5:
            try:
                new_pin = int(input("Enter your new PIN: "))
                account["pin"] = new_pin
                timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                transactions.append(f"{timestamp}|Password/PIN changed successfully")
                print("PIN changed successfully")
            except ValueError:
                print("PIN must contain numbers only")

        elif user == 6:
            print("Your transaction history")
            if transactions:
                for transaction in transactions:
                    print(transaction)
            else:
                print("No transactions yet")

        else:
            print("Please enter an option correctly (only 1 to 6)")
# checking the account number and matching with pin or password to keep the things safer and private....
    try:
        account_number = int(input("Enter your account number: "))
    except ValueError:
        print("Please enter a valid account number")
        continue

    if account_number not in accounts:
        print("Account number not found. Please try again.")
        continue
    else:
        print("Account number found. Please enter your PIN to continue.")
# using for loop to implement the limited number of wrong password....
        for i in range(attempts):
            try:
                entered_pin = int(input("Enter your PIN: "))
            except ValueError:
                print("PIN must contain numbers only")
                entered_pin = None

            if entered_pin == accounts[account_number]["pin"]:
                print("Correct PIN")
                atm(accounts[account_number])
            
            else:
                print("Wrong PIN")
                print(attempts - i - 1, "attempt(s) remaining")
        else:
            print("ATM LOCKED")
