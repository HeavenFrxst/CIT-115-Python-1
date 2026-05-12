# Name: Stevens Alexander Valerio Seijas
# Assignment: Real Estate with Lists
# Reflection: Share what you liked about this assignment? I enjoyed finally being able to use lists in our assignment
#             Share what you struggled with? I struggled with the median function and the loops in the main() function
#             What is a list and how does it work? A list is a group of values, the way it works is by creating a variable and assigning [] to it. values should be separated by commas
#             Give an example of how a list could be used in one of your previous projects? List could've been a great help in the grade analyzer so I could have stored all the letter grades in the list and just run a loop

# Create function to convert the inputs into floats and accept a parameter called "string"
def getFloatInput(sStringSAVS):

    sStringSAVS = sStringSAVS.replace(",", "")
    # Create a forever loop
    while True:
        # Catches an error in case the data type inputted cannot be converted into a float
        try:
            # Store the converted value into a variable
            fString_2_FloatSAVS = float(sStringSAVS)

            # Since we now have a float, we can compare it to a 0 and make sure it's not negative
            if fString_2_FloatSAVS <= 0:
                # If it is a 0 or a negative number, we send the message to the user and create a new input to try again
                sStringSAVS = input("X -> The value cannot be 0 or less. Please try again: ")
                # With the new input, we loop back to the top where we repeat the process until we get a positive numerical value
                continue
            # If it's already a positive numerical value then we can skip the whole process
            else:
                # And just return the float as it is
                return fString_2_FloatSAVS
        except ValueError:
            # If the value is not a numerical value, we send the message to the user and create a new input to try again
            sStringSAVS = input("X -> Please insert a numerical value: ")
            # With the new input, we loop back to the top where we repeat the process until we get a positive numerical value
            continue

# Create a function to get the median of a list and accepts a parameter called "list"
def getMedian(list):

    # This sorts the list from least to greatest
    listSAVS = sorted(list)
    # To get the median, we get the length of the list and divide it by int 2. This gives us the index in the middle of the list
    iMedianSAVS = (len(listSAVS) // 2)

    # If the the length of the list is odd, we just return the middle index
    if len(listSAVS) % 2 != 0:
        # Returns median if the list count is odd
        return listSAVS[iMedianSAVS]
    # If it's an even count, we take a diffent approach
    else:
        # We have to grab the 2 innermost indexes. We do the same as the odd count but instead we add the 2 innermost values and divide them by 2
        iAverageSAVS = (listSAVS[iMedianSAVS] + (listSAVS[iMedianSAVS - 1])) / 2
        # Returns the median of the even list count
        return iAverageSAVS
    

# Create a function to run the core of the program
def main():
    # Creates a list where all the values will be stored, it's empty for now
    SalesVal_ListSAVS = []

    # This will be our switch for the while loop, for now, we'll switch it on
    running = True
    
    # While our switch is on, run this loop
    while running:
        # Ask the user for the property sales value
        iSalesValSAVS = input("Enter property sales value: ")
        # We call our getFloatInput() function and use our values list as the parameter
        iSalesValSAVS = getFloatInput(iSalesValSAVS)
        # Once our string gets converted into a float, we add it to the list
        SalesVal_ListSAVS.append(iSalesValSAVS)
        
        # Create a forever loop that will ask the user if they'd like to input another value
        while True:
            # Asks the user to type Y or N
            sExtra_PromptSAVS = input("Enter another value Y or N: ")
            # Now we create a condition to check if they typed Y
            if sExtra_PromptSAVS.upper() == "Y": 
                # Since they want to input another value, we break out of this inner loop and repeat the outer loop
                break 
            # else if the user tyoes N we stop asking for input
            elif sExtra_PromptSAVS.upper() == "N":
                # We turn our switch to OFF
                running = False
                # And break out of the inner loop. Now both loops will not run
                break
    
    # We sort our final list with vals from least to greatest    
    Sorted_Val_ListSAVS = sorted(SalesVal_ListSAVS)
    # We set up a count for our properties
    iPropertyNumSAVS = 1
    # Create a for loop that will iterate through the values in the list
    for val in Sorted_Val_ListSAVS:
        # Each iteration will print each value from least to greatest and number them
        print(f"Property {iPropertyNumSAVS}:     $           {val:,.2f}")
        # We compound the count every time we iterate
        iPropertyNumSAVS += 1

    # Since our list is ordered from leat to greatest, the minimum is the lowest so it's the first one
    fMinSAVS = Sorted_Val_ListSAVS[0]
    # And the highest value is the very last
    fMaxSAVS = Sorted_Val_ListSAVS[-1]
    # We use the built-in function to add all the values in the list store it
    fTotalSAVS = sum(Sorted_Val_ListSAVS)
    # We get the average by getting the sum of all values in the list and dividing it by the length of the list
    fAverageSAVS = fTotalSAVS / len(Sorted_Val_ListSAVS)
    # Our getMedian() function takes the cake here, we insert our sorted list as the parameter
    fMedianSAVS = getMedian(Sorted_Val_ListSAVS)
    # We get the commission by multiplying the total by .03
    fCommissionSAVS = (fTotalSAVS * .03)


    # We print the information to the screen and format the result with 2 decimal spots and commas
    print(f"Minimum:        $          {fMinSAVS:,.2f}")
    print(f"Maximum:        $          {fMaxSAVS:,.2f}")
    print(f"Total:          $          {fTotalSAVS:,.2f}")
    print(f"Average:        $          {fAverageSAVS:,.2f}")
    print(f"Median:         $          {fMedianSAVS:,.2f}")
    print(f"Commission:     $          {fCommissionSAVS:,.2f}")

# Call our main function
main()