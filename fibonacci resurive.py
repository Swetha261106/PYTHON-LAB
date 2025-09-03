def fibonacci(n):
    if n<=1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)
num = int(input("Enter the position(n) in Fibonacci series:"))
if num<=0:
    print("Fibonacci number does not exist for negative index.")
else:
    print (f"The {num}th Fibonacci number is{fibonacci(num)}")
