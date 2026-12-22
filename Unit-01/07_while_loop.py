# Q1
i = 1

while i <= 10:
    print(i)
    i += 1


# Q2
i = 2

while i <= 20:
    print(i)
    i += 2


# Q3
i = 1
total = 0

while i <= 10:
    total += i
    i += 1

print("Sum =", total)


# Q4
num = int(input("Enter a number: "))
i = 1

while i <= 10:
    print(num, "x", i, "=", num * i)
    i += 1


# Q5
num = int(input("Enter a number: "))
fact = 1
i = 1

while i <= num:
    fact *= i
    i += 1

print("Factorial =", fact)
