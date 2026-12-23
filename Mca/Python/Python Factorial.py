def fact(n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)

print("factorial of 4 is",fact(4))
print("factorial of 5 is",fact(5))
print("factorial of 6 is",fact(6))
print("factorial of 7 is",fact(7))
