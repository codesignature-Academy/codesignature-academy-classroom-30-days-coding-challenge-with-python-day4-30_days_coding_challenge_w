# Write a Python program that:
# 1. Takes an integer input from the user.
# 2. Checks if the number is even or odd.
# 3. Then checks if the number is positive, negative, or zero.
# 4. Prints the results accordingly.



# to take integer input from the user
num = int(input("Enter an integer: "))

if num % 2 == 0:
    print(f"{num} is even.")
else:
    print(f"{num} is odd.")

# to check if the number is positive, negative, or zero
if num > 0:
    print(f"{num} is positive.")
elif num < 0:
    print(f"{num} is negative.")
else:
    print(f"{num} is zero.")