num = int(input("Enter a number: "))

temp = num
power = len(str(num))
sum = 0

while num > 0:
    digit = num % 10
    sum = sum + digit ** power
    num = num // 10

if temp == sum:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")
