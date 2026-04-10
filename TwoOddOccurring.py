# Program to find two numbers that are odd occurring

def printTwoOdd(arr, size):

    # Step 1: xor of all the elements gives xor of two odd occurring numbers
    xorof2 = arr[0]

    # These will hold the two odd occurring numbers
    x = 0
    y = 0

    # Step 2: xor all elements
    for i in range(1, size):
        xorof2 = xorof2 ^ arr[i]

    # Step 3: Get the rightmost set bit (differentiating bit)
    setbit = xorof2 & ~(xorof2 - 1)

    # Step 4: Divide elements into two sets and xor separately
    for i in range(size):
        if (arr[i] & setbit):
            x = x ^ arr[i]
        else:
            y = y ^ arr[i]

    # Step 5: Print results
    print("The two ODD elements are", x, "&", y)


# Create an empty array
arr = []

# Take array size input
arr_size = int(input("Enter the size of the array:"))

# Take array element input
for i in range(arr_size):
    z = int(input("Enter element:"))
    arr.append(z)

# Function call
printTwoOdd(arr, arr_size)