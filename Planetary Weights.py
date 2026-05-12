# Name: Stevens A. Valerio Seijas
# Assignment: Planetary Weights
# Reflection: Share what you liked about this assignment?
#               I enjoyed being able to use the terms we learned in class to use. Seeing it all come together piece by piece was so cool.
#             -Share what you struggled with: 
#               Formatting had me confused in the beginning, I had to go back to the notes but after some reviewing, i got it down.
#             -Explain specifically how you used the Python formatting to align the output
#                I used the : to format the result of weight * SGF. I then realized I can add width by adding a number in front of the semicolon,however it still didn't line up, I had to manually add spaces to align the curly braces so I could get enough space. 
#             -Share exactly three things you learned on this assignment
#                1. Aligning text using semicolon as a replacement for format().
#                2. The importance of organized variables and constants in your code.
#                3. How to use fast strings more effeciently.

# These are the Surface Gravity Factors of each planet. These are constant values that don't change.
MERCURY_SGF = .38
VENUS_SGF = .91
MOON_SGF = .165
MARS_SGF = .38
JUPITER_SGF = 2.34
SATURN_SGF = .93
URANUS_SGF = .92
NEPTUNE_SGF = 1.12
PLUTO_SGF = .066

# Ask the user for information and store it inside of corresponding variables
# Ask for the user's name using the input() function
sNameSAVS = input("What is your name? ")
# Ask for user's weight
fWeightSAVS = float(input("What is your weight on Earth? "))

# Once we have collected the user's name and weight, we can get their weight on each planet by multiplying weight * SGF.
# Using fast strings and formatting, we can print the weight of each planet by adding a "f" before our string to let python know we'll be using variables in our pirnt() function.
print(f"{sNameSAVS}, here are your weights on our Solar System\'s planets and our moon:")

# We multiply the weight * SGF for each planet. Using a ":" lets Python know to format() the result then we add x amount of spaces (padding) and finally we ask it to display "2" "f"loating positions in our output.
print(f"Weight on Mercury:  {fWeightSAVS * MERCURY_SGF:10.2f}")
print(f"Weight on Venus:    {fWeightSAVS * VENUS_SGF:10.2f}")
print(f"Weight on our Moon: {fWeightSAVS * MOON_SGF:10.2f}")
print(f"Weight on Mars:     {fWeightSAVS * MARS_SGF:10.2f}")
print(f"Weight on Jupiter:  {fWeightSAVS * JUPITER_SGF:10.2f}")
print(f"Weight on Saturn:   {fWeightSAVS * SATURN_SGF:10.2f}")
print(f"Weight on Uranus:   {fWeightSAVS * URANUS_SGF:10.2f}")
print(f"Weight on Neptune:  {fWeightSAVS * NEPTUNE_SGF:10.2f}")
print(f"Weight on Pluto:    {fWeightSAVS * PLUTO_SGF:10.2f}")