# Name: Stevens A. Valerio Seijas
# Assignment: Compound Interest
# Reflection: Share what you liked about the assignment? 
#                I enjoyed putting the arithmatic operations to use and being able to create a complete forumla with the given inputs.
#             Share what you struggled with?
#                I had a pretty victorious run with this assignment, I can proudly say I didn't struggle with this assignment at all.
#             Why did you have to use () on the formula to calculate FV? 
#                Because otherwise, Python would calculate the values out of order. The parenthesis allows the values inside of them to be calculated first.
#             Share exactly 3 thrings you leanred on this assignment:
#             1. I learned that Python definitely follows order of operations to calculate any given formula.
#             2. I learned that you can divide an imputed value inside of a single variable.
#             3. I learned to be more confident with my written code and to be less afraid to see an error message in the terminal.

fprincipalSAVS = float(input("Enter the starting principal: "))
fInterestrateSAVS = float(input("Enter the annual interest rate: ")) / 100
fcompoundSAVS = float(input("How many times per year is the interest compounded? "))
finterest_yearsSAVS = float(input("For how many years will the account earn interest? "))
ftotalValueSAVS = fprincipalSAVS * (1 + fInterestrateSAVS / fcompoundSAVS) ** (fcompoundSAVS * finterest_yearsSAVS)

print(f"At the end of {int(finterest_yearsSAVS)} years you will have ${ftotalValueSAVS:,.2f}")