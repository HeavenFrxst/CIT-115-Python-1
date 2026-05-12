# Name: Stevens A. Valerio Seijas
# Assignment: Temperature Converter
# Reflection: Share what you liked about this assignment? I enjoyed putting my knowledge of if-statements to use.
#             Share what you struggled with? When I tested my code and used the lower-case letters, i'd get the output of the next if-statement. I learned that adding "raise SystemExit" was the needed step.
#             Explain how the if/else and if/elif/else works and how they differ. Which one did you code for this assignment?
#               if/else checks for one condition and provides an optional default (else). On the other hand, if/elif/else checks for more than one condition and provides a default as well. The one I used initially was if/else but after in the attempt to polish my code, I discovered that if/elif/else was much better.
#             Share 3 things you learned on this assignment:
#             1. How useful SystemExit is to finalize code in certain scenarios
#             2. The calculations to convert Celsius to Fahrenheit, vice versa
#             3. That if needed, you can use multiple elifs to check for more conditions

# Ask for the user's name
sNameSAVS = input("What is your name? ")
# Give the user a welcome message including their name
print(f"Welcome to Stevens\' temperature converter, {sNameSAVS}: ")
# We ask the user to provide us with a value for temperature
fUserTempSAVS = float(input("Enter a temperature: "))
# We verify the measurement type of the temperature they're providing
sMeasurementSAVS = input("Is the temperature F for Fahrenheit or C for Celsius? ")
# Fahrenheit to Celsius
fFahrenheitFormula = (5.0 / 9) * (fUserTempSAVS - 32)
# Celsius to Fahrenheit
fCelsiusFormula = ((9.0 / 5.0) * fUserTempSAVS) + 32

# Ensures the user doesn't use any other characters
if sMeasurementSAVS != "F" and sMeasurementSAVS != "f" and sMeasurementSAVS != "C" and sMeasurementSAVS != "c":
    print("You may only use Celsius (C) or Fahrenheit (F) for this converter.")
    raise SystemExit

# Checks if the user is inputting Fahrenheit
if sMeasurementSAVS == "F" or sMeasurementSAVS == "f":
    # Makes sure that the user doesn't go over 212 Fahrenheit
    if fUserTempSAVS <= 212:
        print(f"The Celsius equivalent to {int(fUserTempSAVS)}°F is: {fFahrenheitFormula:.1f}°C.")
    else:
        # Otherwise, tell them off!
        print("The temperature cannot be greater than 212°F.")
        raise SystemExit

# Checks if the user is inputting Celsius
elif sMeasurementSAVS == "C" or sMeasurementSAVS == "c":
    # Makes sure that the user doesn't go over 100 Celsius
    if fUserTempSAVS <= 100:
        print(f"The Fahrenheit equivalent {int(fUserTempSAVS)}°C is: {fCelsiusFormula:.1f}°F.")
    else:
        # Tell them off!! x2
        print("The temperature cannot be greater than 100°C.")
        raise SystemExit