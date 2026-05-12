# Name: Stevens Alexander Valerio Seijas
# Assignment: Grade Analyzer
# Reflection: Share what you liked about this assignment? I liked creating something that can actually be used in the real world. I also enjoyed seeing everything coming together.
#             Share what you struggled with? At first I struggled with calculating the right letter grade but I eventually figured it out. What gave me the biggest headache was shrinking the average calculation into a single line.
#             Share how you figure out to drop the lowest grade and how many if statements? 
#               I started by creating a variable for the lowest grade then, I set it to one of the scores. We can't always predict which the lowest grade actually is, so I
#               knew that I had to compare that to the rest of the scores. The lowest of the two get stored in the variable. Next is calculating the average score, since we can create if/else statements in one line,
#               I can just create an equation with if-statements inside of it which translates to --> add all the grades together and subtract fLowestGradeSAVS IF the user typed Y ELSE subtract 0, then divide by 3 IF the user typed Y ELSE divide by 4.
#               This way we don't have to do the calculation more than once.
#             Share 3 things you learned on this assignment:
#               1. I learned the importance and utility of one-line if/else statements.
#               2. I learned that even if the code works, there's always a way to refine it for effeciency.
#               3. I also learned that the instructions can seem overwhelming at first... until you actually get to coding it and it starts fitting together.

# These are constant values, we get the minimum requirement of each letter grade and save them for later
A_PLUS = 97.0
A_MID = 94.0
A_MINUS = 90.0
B_PLUS = 87.0
B_MID = 84.0
B_MINUS = 80.0
C_PLUS = 77.0
C_MID = 74.0
C_MINUS = 70.0
D_PLUS = 67.0
D_MID = 64.0
D_MINUS = 60.0

# Ask for the name of the person we're checking grades for
sNameSAVS = input("Name of person that we are calculating the grades for: ")
# Creates a forever loop until the user provides all valid scores
while True:
    # Catches errors in case the user doesn't use numeric values
    try:
        # Ask for test scores 1, 2, 3 and 4
        iTest1SAVS = int(input("Test 1: "))
        iTest2SAVS = int(input("Test 2: "))
        iTest3SAVS = int(input("Test 3: "))
        iTest4SAVS = int(input("Test 4: "))
        break
    # If a ValueError pops up, we give the user a kind message and repeat the loop
    except ValueError:
        print("Please enter a numerical value.")
        continue
# Ask if they would like to drop the lowest grade and stores it in a variable. The function .upper() capitalizes the input in case the user types in lowercase
sDropGradeSAVS = input("Do you wish to drop the lowest grade Y or N? ").upper()

# Makes sure all of the test scores are greater than 0
if iTest1SAVS < 0 or iTest2SAVS < 0 or iTest3SAVS < 0 or iTest4SAVS < 0:
    print("All Test scores must be greater than 0. Please try again.")
    exit()

# Restrict the response to Y or N
if sDropGradeSAVS != "Y" and sDropGradeSAVS != "N":
    print("Enter Y to drop the lowest grade or N to no drop the lowest grade.")
    exit()

# If the user wants to drop the lowest grade, do this:
if sDropGradeSAVS == "Y":
    # We create a variable to represent the lowest grade and input one of the test scores for now
    iLowestGradeSAVS = iTest1SAVS
    # Since we don't know which of the 4 grades is the lowest, we compare each one to the new variable. The lowest score will be filtered to the variable.
    if iTest2SAVS < iLowestGradeSAVS:
        iLowestGradeSAVS = iTest2SAVS
    if iTest3SAVS < iLowestGradeSAVS:
        iLowestGradeSAVS = iTest3SAVS
    if iTest4SAVS < iLowestGradeSAVS:
        iLowestGradeSAVS = iTest4SAVS
# This is the formula to calculate the average test scores
# In this formula, we check everything in one line. We add all the scores together but if they typed Y then we subtract the lowest grade from the sum and divide by 3.
# If they typed N, then we subtract 0 from the sum (because no grade is dropped) and then divide it by 4.
fAverageGradeSAVS = (iTest1SAVS + iTest2SAVS + iTest3SAVS + iTest4SAVS - (iLowestGradeSAVS if sDropGradeSAVS == "Y" else 0)) / (3 if sDropGradeSAVS == "Y" else 4)

# Calculate what the letter grade of the average score is
# Since we already calculated the average score, we just to match it to the right letter grade
# We use the constants from before and check if the average grade is greater than or equal to each
if fAverageGradeSAVS >= A_PLUS:
    sLetterGradeSAVS = "A+"
elif fAverageGradeSAVS >= A_MID:
    sLetterGradeSAVS = "A"
elif fAverageGradeSAVS >= A_MINUS:
    sLetterGradeSAVS = "A-"
elif fAverageGradeSAVS >= B_PLUS:
    sLetterGradeSAVS = "B+"
elif fAverageGradeSAVS >= B_MID:
    sLetterGradeSAVS = "B"
elif fAverageGradeSAVS >= B_MINUS:
    sLetterGradeSAVS = "B-"
elif fAverageGradeSAVS >= C_PLUS:
    sLetterGradeSAVS = "C+"
elif fAverageGradeSAVS >= C_MID:
    sLetterGradeSAVS = "C"
elif fAverageGradeSAVS >= C_MINUS:
    sLetterGradeSAVS = "C-"
elif fAverageGradeSAVS >= D_PLUS:
    sLetterGradeSAVS = "D+"
elif fAverageGradeSAVS >= D_MID:
    sLetterGradeSAVS = "D"
elif fAverageGradeSAVS >= D_MINUS:
    sLetterGradeSAVS = "D-"
else:
    sLetterGradeSAVS = "F"

# Once we've calculated the average grade and the letter grade, we print out the message and format.
print(f"{sNameSAVS}'s test average is: {fAverageGradeSAVS:.1f}")
print(f"Letter Grade for the test is: {sLetterGradeSAVS}")