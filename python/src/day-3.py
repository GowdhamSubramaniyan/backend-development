#Bank ATM Authentication System.
account_number=1234
account_pin=45678
account_balance=5000
withdraw_amount=1000

if account_number==1234 and account_pin==45678:
    print("Authentication Successful")
    if withdraw_amount <= account_balance:
        print(f"Your account balance is: ${account_balance - withdraw_amount}")
    else:
        print("Insufficient funds")

else:
    print("Authentication Failed")