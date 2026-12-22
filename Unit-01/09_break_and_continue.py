# Q1
for i in range(1, 11):
    if i == 6:
        break
    print(i)


# Q2
for i in range(1, 11):
    if i == 5:
        continue
    print(i)


# Q3
for i in range(1, 51):
    if i % 7 == 0:
        print(i)
        break


# Q4
for i in range(1, 21):
    if i % 2 == 0:
        continue
    print(i)


# Q5
while True:
    num = int(input("Enter a number: "))

    if num == 0:
        break

    print(num)
