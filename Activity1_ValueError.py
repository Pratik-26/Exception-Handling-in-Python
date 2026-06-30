# ----------------------------------------------------
# Activity 1 : Value Error Exception
# ----------------------------------------------------

# Try to convert user input into an integer
try:

    number = int(input("Enter a number: "))

    print("The number entered is", number)

# Handle invalid integer input
except ValueError as error:

    print("Exception:", error)