def show(n):
    if(n == 0):    #0 will be the base case for recursion. It will not print 0 and will stop the recursion when n is 0.
        return
    print(n)
    show(n-1)

show(7)