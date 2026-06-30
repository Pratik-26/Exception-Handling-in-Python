# ----------------------------------------------------
# Buffer Activity
# Try Except Example
# ----------------------------------------------------

try:

    number = int(input("Enter a Number: "))

    print("Square =", number ** 2)

except ValueError:

    print("Please enter only whole numbers.")