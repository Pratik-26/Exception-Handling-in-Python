# ----------------------------------------------------
# Assignment
# Age Counter
# ----------------------------------------------------

try:

    age = int(input("Enter your age: "))

    print()

    if age % 2 == 0:

        print("Age is Even.")

    else:

        print("Age is Odd.")

except ValueError:

    print("Invalid Age! Please enter only whole numbers.")
    