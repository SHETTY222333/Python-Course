# 6. ATM Withdrawal
# If the withdrawal amount is less than or equal to the account balance, display Withdrawal successful; otherwise, display Insufficient balance.
# Test Case 1
# Input: Balance: 5000, Withdrawal: 2000
# Output: Withdrawal successful
# Test Case 2
# Input: Balance: 1500, Withdrawal: 2000
# Output: Insufficient balance

Account_balance = int(input("Balance Amount"))
Withdraw_amount = int(input("Enter the amount"))
if Withdraw_amount <= Account_balance:
    print("Withdraw successful")
else:
    print("Insufficient balance")