# Name: Stevens Alexander Valerio Seijas
# Assignment: Compound Loops
# Reflection: Share what you liked about this assignment? I enjoyed creating blocks of code that do their own jobs and then putting them together to make the whole program work.
#             Share what you struggled with? I had trouble deciding if I should make one big function or have them separated. In the end, I realized it'd be better to have them each do a specific job.
#             Explain the common and difference of Python while and for loops.
#             Which type of loops did you use for this assignment and why? I used both while and for loops. My reason is beacause I insist on asking the user for proper input which I need "while" loops and to be able to iterate through the months, i needed to use a "for" loop.
#             How many loops are present in your code? A total of 6 loops
#             Share 3 things you learned on this assignment:
#             1. How to effectively use functions and receive/return input
#             2. How to properly catch errors and prevent a red screen
#             3. The convenience of loops and the power they have

# Function to receive the deposit
def Deposit():
    # Create a forever loop
    while True:
        # Error handling in case the user types something other than a number, stays in the loop
        try:
            fdepositSAVS = float(input("What is your deposit? "))
        except ValueError:
            # Prompt the user to type a numeric value
            print("Please enter a numeric value.")
            continue
        # Enforces that the deposit amount must be greater than 0, stays in the loop
        if fdepositSAVS <= 0:
            print("The deposit amount must be greater than 0.")
            continue
        else:
            # Once we get a numeric value and it's greater than 0, we return it
            return fdepositSAVS

# Function to receive the interest rate percentage
def Monthly_Interest_Rate():
    # Create a forever loop
    while True:
        # Error handling in case the user types something other than a number, repeats in the loop
        try:
            fInterest_RateSAVS = float(input("What is the interest rate percentage? "))
        except ValueError:
            # Prompt the user to type a numeric value
            print("Please enter a numeric value. (No symbols)")
            continue
        # Enforces that the interest rate must be greater than 0, repeats in the loop
        if fInterest_RateSAVS <= 0:
            print("The interest rate must be greater than 0.")
            continue
        # Once we receive a numeric value greater than 0, we calculate the Monthly interest rate
        # We convert the percent into a decimal and devide by 12
        else:
            fMonthlyInterestRateSAVS = (fInterest_RateSAVS / 100) / 12
            # We return the monthly interest
            return fMonthlyInterestRateSAVS
            
# Function to receive the # of months
def Months():
    # Create a forever loop
    while True:
        # Error handling in case the user types something other than a number, repeats in the loop
        try:
            imonthsSAVS = int(input("What is the number of months? "))
        except ValueError:
            # Prompt the user to type a numeric value
            print("Please enter a numeric value.")
            continue
        # Enforces that the # of months must be greater than 0, repeats in the loop
        if imonthsSAVS <= 0:
            print("The number of months must be greater than 0.")
            continue
        # Once we have a numeric value and a positive # of months, we return it
        else:
            return imonthsSAVS

# Functions to receive the goal amount
def Goal():
    # Create a forever loop
    while True:
        # Error handling in case the user types something other than a number, repeats in the loop
        try :
            fGoalSAVS = float(input("What is your goal amount? "))
        except ValueError:
            print("Please enter a numeric value.")
            continue
        # Enforces that the goal amount must be a positive, repeats in the loop
        if fGoalSAVS < 0:
            print("The goal amount must be 0 or greater.")
            continue
        else:
            # We return the goal amount
            return fGoalSAVS

# Function where all the fun happens!!! Here, we collect 4 parameters which each represent the values we've filtered through our functions
# In this function, we show the compound interest as well as calculate the # of months to reach the goal amount
def main(fBalanceSAVS, fimonthsSAVS, fMonthly_rateSAVS, fGoalSAVS):
    # We create a while loop that itereates through the # of months given by the user
    for imonth in range(1, fimonthsSAVS + 1, 1):
        # This variable represents the amount of money the user gained from interest each month
        # We multiply the user's balance by the monthly rate to receive this
        fInterest_4_MonthSAVS = fBalanceSAVS * fMonthly_rateSAVS
        # We compound the interest gained and add it to their balance every month
        fBalanceSAVS += fInterest_4_MonthSAVS
        # We then print out each month along with the corresponding balance for the month
        print(f"Month:        {imonth}        Account Balance is: ${fBalanceSAVS:,.2f}")

    # This while will estimate how many months it will take to reach their goal amount
    itotalMonths = 1
    while fBalanceSAVS < fGoalSAVS:
        # Once again, we calculate the interest compounded every month and add it to the balance
        fInterest_4_MonthSAVS = fBalanceSAVS * fMonthly_rateSAVS
        fBalanceSAVS += fInterest_4_MonthSAVS
        # We keep adding up the months until the goal amount is reached
        itotalMonths += 1
    
    # We print the number of months it will take for the guest to reach their goal amount
    print(f"It will take: {itotalMonths} months to reach the goal of ${fGoalSAVS:,.2f}")

# Start the engines!
# We call our functions and assign their returned values into corresponsing variables
# Deposit() gets called and returned value is stored
fDepositSAVS = Deposit()
# Monthly_Interest_Rate() gets called and returned value is stored
fMonthlyRateSAVS = Monthly_Interest_Rate()
# Months() gets called and returned value is stored
iMonthsSAVS = Months()
# Goal() gets called and returned value is stored
fGoalSAVS = Goal()
# main() gets called and we use our 4 functions as the parameters for the main() function
main(fDepositSAVS, iMonthsSAVS, fMonthlyRateSAVS, fGoalSAVS)