def factorial_recursive(n):
    if(n==0 or n==1):
        return 1
    return n*factorial_recursive(n-1)

print(factorial_recursive(5))


# when function calls itself then it is called the recursion and function called recursive function
