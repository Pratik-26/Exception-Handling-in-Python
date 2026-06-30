# ----------------------------------------------------
# Activity 2 : Multiple Exceptions
# ----------------------------------------------------

try:

    # Enter numbers like: 10,5
    num1, num2 = eval(input("Enter two numbers separated by a comma: "))

    result = num1 / num2

    print("Result =", result)

# Division by zero
except ZeroDivisionError:

    print("Division by zero is error!!")

# Wrong syntax
except SyntaxError:

    print("Comma is missing. Enter values like: 10, 5")

# Any other exception
except:

    print("Wrong Input")

# Runs if no exception occurs
else:

    print("No Exceptions")

# Always executes
finally:

    print("This will execute no matter what.")