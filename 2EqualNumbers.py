# Program to check if user input numbers are equal without using any comparison operator

def checkIfSame(num1, num2):

# User XOR operator as a^a is always 0
 if ((num1 ^ num2) != 0):
    print("Numbers are not equal")
 else:
    print("Numbers are equal")

# Taking input
num1 = int(input("Enter first number to compare:"))
num2 = int(input("Enter second number to compare:"))

checkIfSame(num1, num2)

