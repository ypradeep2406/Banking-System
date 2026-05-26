# ATM Withdrawal Validation System

print(" Welcome to ATM Banking System")

# Correct ATM PIN
correct_pin = "1234"

# User Inputs
name = input(" Enter Account Holder Name: ")
balance = float(input(" Enter Account Balance: "))
daily_limit = float(input(" Enter Daily Withdrawal Limit: "))
withdrawn_today = float(input(" Amount Withdrawn Today: "))
entered_pin = input(" Enter ATM PIN: ")
withdraw_amount = float(input(" Enter Withdrawal Amount: "))

# ATM Validation
if entered_pin != correct_pin:
    print(" Transaction Failed: Invalid PIN")

elif withdraw_amount <= 0:
    print(" Transaction Failed: Invalid withdrawal amount")

elif withdraw_amount > balance:
    print(" Transaction Failed: Insufficient balance")

elif (withdrawn_today + withdraw_amount) > daily_limit:
    print(" Transaction Failed: Daily limit exceeded")

elif (balance - withdraw_amount) < 1000:
    print(" Transaction Failed: Minimum balance rule violated")

else:
    remaining_balance = balance - withdraw_amount

    print(" Transaction Successful")
    print(" Remaining Balance:", remaining_balance)

# Transaction Summary
print("\n Transaction Summary")
print("----------------------------")
print(" Account Holder:", name)
print(" Current Balance:", balance)
print(" Withdrawal Amount:", withdraw_amount)
print(" Daily Limit:", daily_limit)
print(" Withdrawn Today:", withdrawn_today)