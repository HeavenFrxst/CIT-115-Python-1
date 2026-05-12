# Name: Stevens Alexander Valerio Seijas
# Assignment: Paint Estimator
# Reflection: Share what you liked about this assignment? I really enjoyed fitting all the pieces together. Seeing how the functions and returned values worked together was very exciting.
#             Share what you struggled with? I struggled with the first function and trying to find a way to keep asking for the same specific value until it was given a valid one without exiting or having to restart the program but I went back to my older functions and made sense of it.
#             Explain in your own words what a function is and how to code and use one? A function is a reusable block of code that accepts parameters. To use a function, you must first use "def" "functionName" add () and a colon (All code inside of the function must be indented).
#             In your own words share 2 reasons why you should code functions: 
#             1. Because they can be executed as many times as you need
#             2. Because they can be used across multiple programs for similar uses

# Import math module and nickname it a m
import math as m

# Create function to convert the inputs into floats and accept a parameter called "string"
def getFloatInput(stringSAVS):
    # Create a forever loop
    while True:
        # Catches an error in case the data type inputted cannot be converted into a float
        try:
            # Store the converted value into a variable
            fString_2_FloatSAVS = float(stringSAVS)

            # Since we now have a float, we can compare it to a 0 and make sure it's not negative
            if fString_2_FloatSAVS <= 0:
                # If it is a 0 or a negative number, we send the message to the user and create a new input to try again
                stringSAVS = input("X -> The value cannot be 0 or less. Please try again: ")
                # With the new input, we loop back to the top where we repeat the process until we get a positive numerical value
                continue
            # If it's already a positive numerical value then we can skip the whole process
            else:
                # And just return the float as it is
                return fString_2_FloatSAVS
        except ValueError:
            # If the value is not a numerical value, we send the message to the user and create a new input to try again
            stringSAVS = input("X -> Please insert a numerical value: ")
            # With the new input, we loop back to the top where we repeat the process until we get a positive numerical value
            continue

# Create a function to get the total gallons of paint and accept two parameters: the square feet and feet per gallon inputs
def getGallonsOfPaint(fSquare_FeetSAVS, fFeet_per_GallonSAVS):
    # We get the total amount of gallons by dividing the square feet / feet per gallon
    fTotal_GallonsSAVS = fSquare_FeetSAVS / fFeet_per_GallonSAVS
    # Since we can only purchase full gallons, we use the math.ceil() which allows us to round up! This .ceil() also converts our float into an int
    iTotal_GallonsSAVS = m.ceil(fTotal_GallonsSAVS)
    # We then return the total number of gallons as an int
    return iTotal_GallonsSAVS
    
# Create a fuction to get the total labor hours and we accept two parameters: the labor hours and total gallons we received from the getFloatInput() function
def getLaborHours(fLabor_HoursSAVS, iTotal_GallonsSAVS):
    # We get the total labor hours by multiplying the labor hours by the total gallons
    fTotal_Labor_HoursSAVS = fLabor_HoursSAVS * iTotal_GallonsSAVS
    # We then return the total number of labor hours
    return fTotal_Labor_HoursSAVS

# Create a function to get the total labor cost and accept two parameters: labor hours and labor charge inputs
def getLaborCost(fLabor_HoursSAVS, fLabor_ChargeSAVS):
    # We get the total labor cost by multiplying the labor hours by the labor charge
    fTotal_Labor_CostSAVS = fLabor_HoursSAVS * fLabor_ChargeSAVS
    # We then return the total labor cost
    return fTotal_Labor_CostSAVS

# Create a function to get the total paint cost and accept two parameters: total gallons from the getGallonsOfPaint() function and paint price
def getPaintCost(iTotal_GallonsSAVS, fPaint_PriceSAVS):
    # We multiply the total number of gallons by the paint price
    fTotal_Paint_CostSAVS = iTotal_GallonsSAVS * fPaint_PriceSAVS
    # We then return the total paint cost
    return fTotal_Paint_CostSAVS

# Create a function to get the sales tax depending on which state the job is in and accepts 3 parameters: the state the job is in, the total labor cost from the getLaborCost() function and total paint cost from getPaintCost() function
def getSalesTax(sStateSAVS, fTotal_Labor_CostSAVS, fTotal_Paint_CostSAVS):
    # All other states do not have sales tax (NH included because .0 == 0.)
    # We set the sales tax to 0 as a default
    fSales_TaxSAVS = 0.
    # checks if the state is CT of VT. CT and VT both have .06 sales tax so we check for both in the same line
    # We use .lower() to make sure we get a proper match
    if sStateSAVS.lower() == "ct" or sStateSAVS.lower() == "vt":
        # Change the value of the sales tax variable
        fSales_TaxSAVS = .06
        # If the state is MA we change the value to .0625
    elif sStateSAVS.lower() == "ma":
        fSales_TaxSAVS = .0625
        # If the state is ME we change the value to .085
    elif sStateSAVS.lower() == "me":
        fSales_TaxSAVS = .085
        # If the state is RI we change the value to .07
    elif sStateSAVS.lower() == "ri":
        fSales_TaxSAVS = .07
    
    # then we return the result of the following equation: final sales tax * (total labor cost + total paint cost)
    return fSales_TaxSAVS * (fTotal_Labor_CostSAVS + fTotal_Paint_CostSAVS)

# Create a function that will show the cost estimate to the user as a message and create a file with that information with all the total returned values, the last name and sales tax
def showCostEstimate(itotal_gallonsSAVS, ftotal_labor_hoursSAVS, ftotal_paint_costSAVS, ftotal_labor_costSAVS, fsales_taxSAVS, sLast_NameSAVS):
       # Print the total number of gallons
       print(f"Gallons of paint: {itotal_gallonsSAVS}")
       # Print the total hours of labor and format with 1 decimal position
       print(f"Hours of labor: {ftotal_labor_hoursSAVS:.1f}")
       # Print the total cost of paint and format with 2 decimal positions
       print(f"Paint charges: ${ftotal_paint_costSAVS:,.2f}")
       # Print the total cost of labor and format with 2 decimal positions
       print(f"Labor charges: ${ftotal_labor_costSAVS:,.2f}")
       # Print the sales tax and format with 2 decimal positions
       print(f"Tax: ${fsales_taxSAVS:.2f}")
       # Add up all the costs and store it in a variable
       fTotal_CostSAVS = ftotal_labor_costSAVS + ftotal_paint_costSAVS + fsales_taxSAVS
       # Print the total cost of the job we add a comma and 2 decimal positions
       print(f"Total cost: ${fTotal_CostSAVS:,.2f}")
       
       # We will now create a file that stores the estimate to a file with the customer's last name
       # We concatenate the last name to the file name
       sFileNameSAVS = f"{sLast_NameSAVS.capitalize()}_PaintJobOutput.txt"
       # We create a file and pass the variable with the customer's last name then pass the second parameter "w" to write to the file
       outfileSAVS = open(sFileNameSAVS, "w")
       # We write the information to the file as it was printed on the screen while making sure to add a new line at the end
       outfileSAVS.write(f"Gallons of paint: {itotal_gallonsSAVS}" + "\n")
       outfileSAVS.write(f"Hours of labor: {ftotal_labor_hoursSAVS:.1f}" + "\n")
       outfileSAVS.write(f"Paint charges: ${ftotal_paint_costSAVS:,.2f}" + "\n")
       outfileSAVS.write(f"Labor charges: ${ftotal_labor_costSAVS:,.2f}" + "\n")
       outfileSAVS.write(f"Tax: ${fsales_taxSAVS:,.2f}" + "\n")
       outfileSAVS.write(f"Total cost: ${fTotal_CostSAVS:,.2f}" + "\n")
       
       # We close the file to make sure that there are no leaks or corrupted data
       outfileSAVS.close()
       
       # We inform the user that the file was created and include the name
       print(f"File: {sFileNameSAVS} was created.")

# In the main() function we start organizing how we want the code to be executed
def main():
    # Ask for the square feet
    sSquare_FeetSAVS = input("Enter wall space in square feet: ")
    # We convert and filter the value into a float with the getFloatInput() function and pass the input
    fSquare_FeetSAVS = getFloatInput(sSquare_FeetSAVS)
    
    # Ask for the paint price
    sPaint_PriceSAVS = input("Enter paint price per gallon: ")
    # We convert and filter the value into a float with the getFloatInput() function and pass the input
    fPaint_PriceSAVS = getFloatInput(sPaint_PriceSAVS)
    
    # Ask for the feet pet gallon
    sFeet_Per_GallonSAVS = input("Enter feet per gallon: ")
    # Convert and filter the value into a float with the getFloatInput() function and pass the input
    fFeet_Per_GallonSAVS = getFloatInput(sFeet_Per_GallonSAVS)
    
    # Ask for the labor hours
    sLabor_HoursSAVS = input("How many labor hours per gallon? ")
    # Convert and filter the value into a float with the getFloatInput() function and pass the input
    fLabor_HoursSAVS = getFloatInput(sLabor_HoursSAVS)
    
    # Ask for the charge per hour
    sLabor_ChargeSAVS = input("Labor charge per hour? ")
    # Convert and filter the value into a float with the getFloatInput() function and pass the input
    fLabor_ChargeSAVS = getFloatInput(sLabor_ChargeSAVS)
    
    # Ask for the state
    sStateSAVS = input("State job is in: ")
    # Ask for the customer's last name
    sLast_NameSAVS = input("Customer\'s last name: ")
    
    # Now we store the returned values of each function into variables and pass in the corresponding parameters
    # Store the total gallons of paint and pass the square feet and feet per gallon values inputs as parameters
    iTotal_GallonsSAVS = getGallonsOfPaint(fSquare_FeetSAVS, fFeet_Per_GallonSAVS)
    # Store the total labor hours and pass the labor hours input and total gallons returned value as parameters
    fTotal_Labor_HoursSAVS = getLaborHours(fLabor_HoursSAVS, iTotal_GallonsSAVS)
    # Store the the total labor cost and pass the returned value of total hours and labor charge input as parameters
    fTotal_Labor_CostSAVS = getLaborCost(fTotal_Labor_HoursSAVS, fLabor_ChargeSAVS)
    # Store the total paint cost and pass the total gallons returned value and the paint price input as parameters
    fTotal_Paint_CostSAVS = getPaintCost(iTotal_GallonsSAVS, fPaint_PriceSAVS)
    # Store the total sales tax and pass the state input, the total labor cost and total paint cost as parameters
    fSales_TaxSAVS = getSalesTax(sStateSAVS, fTotal_Labor_CostSAVS, fTotal_Paint_CostSAVS)
    
    # We then call the showCostEstimate() which executes the message that the user will see and creates the file with the corresponding information
    # The parameters consist of all the totals, the sales tax and last name
    showCostEstimate(iTotal_GallonsSAVS, fTotal_Labor_HoursSAVS, fTotal_Paint_CostSAVS, fTotal_Labor_CostSAVS, fSales_TaxSAVS, sLast_NameSAVS)

# We call the main function to execute program (PRESS THE RED BUTTON!!!)
main()