def is_even(n):
    return n % 2 == 0
print(is_even(4))   
print(is_even(7))  

def max_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    else:
        return c
print(max_of_three(10, 25, 7))  

with open("goals.txt", "w") as f:
    for i in range(1, 4):
        goal = input(f"Enter goal {i}: ")
        f.write(goal + "\n")
with open("goals.txt", "r") as f:
    print(f.read())
try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result:", a / b)
except ValueError:
    print("Please enter numbers only!")
except ZeroDivisionError:
    print("Cannot divide by zero!")