#3. Voting Eligibility
# If a person's age is 18 or above, display Eligible to vote; otherwise, display Not eligible to vote.
# Test Case 1
# Input: Age: 22
# Output: Eligible to vote
# Test Case 2
# Input: Age: 16
# Output: Not eligible to vote

Age = int(input())
if Age < 18:
    print("Not Eligible to Vote")
else: 
    print("Eligible to Vote")