#write a recursive function to calculate the sum of first n natural numbers.
def add(n):
    if (n == 0):
        return 0
    
    return add(n - 1) + n

print(add(5))