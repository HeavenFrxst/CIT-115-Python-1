# Name: Stevens Alexander Valerio Seijas
# Assignment: Capstone Coding Project: Banking System
# Reflection: Share what you liked about this assignment? I enjoyed working with files, this assignment helped me practice them so much.
#             Share what you struggled with? I struggled so much with the alignment of the characters and aligning everything properly
#             Explain in your own 100-150 words what you learned this semester and how each of your previous coding assignments helped to prepare you to code this project?
#             I learned so many things from this class. While I did have some basic understanding of Python's fundamentals, I had difficulty implementing what I learned into actual, useful code.
#             The previous assignments have helped me turn what I learned into actual code that will show me where I'm lacking and where to improve'. The things we learned like functions, lists, data types
#             and more have helped me find the confidence I needed to get my code actually working and create a useful program that has some weight to it. Thank you very much for a great semester! 

# Create a function that asks for a deposit amount and returns it as a numerical value
def PromptForInput(sUser_inputSAVS):
    # Create a forever loop
    while True:
        # Catches an error in case the data type inputted cannot be converted into a float
        try:
            # Store the converted value into a variable
            fConverted_InputSAVS = float(sUser_inputSAVS)

            # Since we now have a float, we can compare it to a 0 and make sure it's not negative
            if fConverted_InputSAVS <= 0:
                sUser_inputSAVS = input("Enter a number that is > 0: ")
                # We loop back to the top where we repeat the process until we get a positive numerical value
                continue
            # If it's already a positive numerical value then we can skip the whole process
            else:
                # And just return the float as it is
                return fConverted_InputSAVS
        # If the value is not a numerical value, we send the message to the user and create a new input to try again
        except ValueError:
        # Let the user know that we need a numerical value
            sUser_inputSAVS = input("Enter a numerical value: ")
            
            # We loop back to the top where we repeat the process until we get a positive numerical value
            continue

# Function will deposit the inserted amount, accepts two parameters: the balance and transaction history
def Deposit():
    # Call the PromptForInput() function to ask for a deposit amount
    fDeposit_AmountSAVS = PromptForInput(input("Enter a deposit amount: ").replace(",", ""))
    # Catch errors while trying to open files
    try:
        # We open the balance.txt file created first in main() as balanceSAVS
        with open("balance.txt", "r") as BalanceFileSAVS:
            # We read the amount stored in the file, convert it to a float and store it in a variable
            fExtracted_BalanceSAVS = float(BalanceFileSAVS.read())
     # If the file is not found, we let the user know           
    except FileNotFoundError:
        print("balance.txt not found")
    
    # We then sum up the balance + the deposit
    fExtracted_BalanceSAVS += fDeposit_AmountSAVS
    
    # Open the file again, this time to write
    with open("balance.txt", "w") as BalanceFileSAVS:
        # To the file we overwrite the new balance
        BalanceFileSAVS.write(str(fExtracted_BalanceSAVS))

    # Here we create another file for the transaction history
    with open("transaction_history.txt", "a") as TransactionFile:
        # We record the deposit that was made and write it to the file
        TransactionFile.write(f"{'Deposited:':<15}${fDeposit_AmountSAVS:>15,.2f}\n")
    # Print a message to the user with the new balance
    print(f"Deposit successful! New Balance: $      {fExtracted_BalanceSAVS:,.2f}")

# This is a function that will ask for input to withdraw from the user balance and store the transaction
def Withdraw():
    # Ask for a Withdraw amount
    fWithdraw_AmountSAVS = PromptForInput(input("Enter a withdraw amount: ").replace(",", ""))
    # We open the balance.txt file created first in main() as balanceSAVS
    with open("balance.txt", "r") as BalanceFileSAVS:
        # We read the amount stored in the file, convert it to a float and store it in a variable
        fCurrent_Balance = float(BalanceFileSAVS.read())
    # Check if the user is trying to withdraw more funds than they have in their balance
    if fCurrent_Balance < fWithdraw_AmountSAVS:
        # Send them a message to let them know
        print("Insufficient funds.")
        # Exit out of the program
        return
    else:
        # If the user has enough in their balance, we substact it from the total balance
        fCurrent_Balance -= fWithdraw_AmountSAVS    
        # We then open balance.txt again and record the new balance
        with open("balance.txt", "w") as BalanceFileSAVS:
            BalanceFileSAVS.write(str(fCurrent_Balance))

        # Just like before, we record the transaction in transaction_history.text
        with open("transaction_history.txt", "a") as TransactionFile:
            TransactionFile.write(f"{'Withdrew:':<15}${fWithdraw_AmountSAVS:>15,.2f}\n")
        # We then let the guest know about their new balance
        print(f"Withdrawal successful! New Balance: $      {fCurrent_Balance:,.2f}")

# This fucntion will return the user's total balance
def CheckBalance():
    # Catch an error in case the file doesn't exist
    try: 
        # Open the balance.txt file and read the amount
        with open("balance.txt", "r") as BalanceFileSAVS:
            # Read the amount, convert it to a float and store it in a variable
            fBalanceSAVS = float(BalanceFileSAVS.read())
            # Print to the screen the user's total balance
            print(f"Your current balance is: $       {fBalanceSAVS:,.2f}")
    # In case the file is not found
    except FileNotFoundError:
        # Print error to the screen
        print("balance.txt not found")

# This function will return the transaction history to the user
def TransactionHistory():
    # Create a variable for the width of our border
    iBorderWidthSAVS = 54
    # Add the symbols and concatenate
    sTopBorderSAVS = "+" + ("-" * iBorderWidthSAVS) + "+"
    # print title
    print("Transaction History: \n")
    # Close off the bottom of the box
    print(sTopBorderSAVS)

    # Handling errors in case we run into any
    try:
        # Open our transaction file and read it
        with open("transaction_history.txt", "r") as TransactionFile:
            # This for loop will help us iterate through the lines in the file
            for line in TransactionFile:
                # Strip away the \n char at the end of the line
                sLineSAVS = line.strip()
                # Center the returned value with the width
                print(f"|{sLineSAVS:^{iBorderWidthSAVS}}|")
    # Throws error in case the file is not found
    except FileNotFoundError:
        print("No transaction history available")
    print(sTopBorderSAVS)

# This function will ask for an interest rate, calculate the earned interest and compound it
def InterestApplication():
     # Catches error in case the file doesn't exist
    try:
        # Open the balance.txt file
        with open("balance.txt", "r") as BalanceFileSAVS:
            # Convert string to float
            fCurrentBalanceSAVS = float(BalanceFileSAVS.read())
    except FileNotFoundError:
        print("balance.txt not found")
    
    # If the balance is 0, we let the user know that no interest will be accumulated and return nothing
    if fCurrentBalanceSAVS == 0:
        print(f"Your balance is ${int(fCurrentBalanceSAVS)}. No interest will be accumulated.")
        return
    # If the balance is greater than 0, interest can be accumulated
    else:
        # Prompt the user to insert an interest rate
        sInterestRate_PromptSAVS = PromptForInput(input("Enter interest rate: ").replace(",", ""))
        # Calculates the interest rate earned based on the balance and interest rate
        fEarnedInterestSAVS = ((sInterestRate_PromptSAVS / 100) / 12) * fCurrentBalanceSAVS
        # Add the interest to our total balance
        fCurrentBalanceSAVS += fEarnedInterestSAVS

        # Open our balance.txt file once more to overwrite the balance
        with open("balance.txt", "w") as BalanceFileSAVS:
            BalanceFileSAVS.write(str(fCurrentBalanceSAVS))
        
        # Try to catch errors in case the file doesn't exist
        try:
            # open the transaction_history file and write the transaction to the file
            with open("transaction_history.txt", "a") as TransactionFile:
                # format the transaction into the file
                TransactionFile.write(f"{'Interest:':<15}${fEarnedInterestSAVS:>15,.2f}\n")
        except FileNotFoundError:
            print("transaction_history.txt does not exist")
        # print the information to the screen
        print(f"Interest applied:     $          {fEarnedInterestSAVS:,.2f}!  New balance:  $        {fCurrentBalanceSAVS:,.2f}")

        
# This main function is where we organize everything to it can run in the order we want
def main():
    # Print a welcome message
    print("Welcome to Stevens Valerio's Python Mini Banking System \n")
    # Create a list with our options
    optionsSAVS = ["1. Deposit Money", "2. Withdraw Money", "3. Check Balance", "4. View Transaction History", "5. Calculate and Apply Interest", "6. Exit"]
    # Loops through the options and print them to the screen
    for option in optionsSAVS:
        print(option + "\n")
    
    # When main runs, we'll append '0' to create the text file. If the file has not been created yet, we'll create a new one in this more
    with open("balance.txt", "a") as Balance_FileSAVS:
        # writes 0 to the file
        Balance_FileSAVS.write("0")

    # Prompt the user to pick out of 6 choices
    # We create a forever loop
    while True:
        # We collect the option from the user
        sSelection_PromptSAVS = input("Choose an option (1-6): ")
        # Now we try to match and execute depending on the option
        match sSelection_PromptSAVS:
             # If 1, we run the Deposit() function and repeat the loop
            case "1":
                Deposit()
                continue
             # If 2, we run the Withdraw() function and repeat the loop
            case "2":
                Withdraw()
                continue
             # If 3, we run the CheckBalance() function and repeat the loop
            case "3":
                CheckBalance()
                continue
             # If 4, we run the TransactionHistory() function and repeat the loop
            case "4":
                TransactionHistory()
                continue
            # If 5, we run the InterestApplication() function and repeat the loop
            case "5":
                InterestApplication()
                continue
            # If 6, we print the message to the screen thanking the user and break out of the loop
            case "6":
                print("Thank you for using the banking system and Statement Generated. Goodbye!")
                break
             # In case the user types something else than 1-6, we keep asking
            case _:
                continue




main()