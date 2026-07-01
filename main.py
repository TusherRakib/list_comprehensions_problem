if __name__ == '__main__':
    # Read the maximum bounds for coordinates x, y, and z from user input
    x = int(input())
    y = int(input())
    z = int(input())
    
    # Read the target sum 'n' that coordinates must not equal
    n = int(input())

    # Initialize an empty list to store the valid coordinates
    result = [] 
    
    # Loop through all possible values of i from 0 up to and including x
    for i in range(x + 1):
        # Loop through all possible values of j from 0 up to and including y
        for j in range(y + 1):
            # Loop through all possible values of k from 0 up to and including z
            for k in range(z + 1):
                # Check if the sum of the current coordinates is NOT equal to n
                if i + j + k != n:
                    # If the condition is met, append the coordinate list [i, j, k] to result
                    result.append([i, j, k])
    
    # Print the final list of valid coordinates
    print(result)
