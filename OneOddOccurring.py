# Program to find the element not making a pair

# Function to calculate the number that is odd occurring

def OddOccurring(arr):

    # Initialize result
    res = 0

    # Traverse the array
    for element in arr:
        # XOR with the result
        res = res ^ element

    return res

# Initialise our array
arr = []

# Take array size as input
n = int(input("Enter the size of the array:"))

# Take array element input
while(n):
    num = int(input("Enter your number:"))
    arr.append(num)
    n -= 1
print("\nThe odd occurring number is:", OddOccurring(arr))