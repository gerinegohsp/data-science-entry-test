
def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    
    # Check if both are numeric
    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        return -1
    
    # Swap without extra variable
    x = x + y
    y = x - y
    x = x - y
    
    print("Swapped values:")
    print("x =", x)
    print("y =", y)

# Task 2
print(swap("Apple", 10))
swap(9, 17)

