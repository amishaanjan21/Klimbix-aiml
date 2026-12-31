n = int(input("Enter a number: "))
if n % 2 == 0:
    print("Even")
else:
    print("Odd")

n = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

n = int(input("Enter n: "))
total = 0
for i in range(1, n + 1):
    total += i
print("Sum:", total)    

secret = 7
guess = int(input("Guess the number: "))
while guess != secret:
    guess = int(input("Wrong, try again: "))
print("Correct!")