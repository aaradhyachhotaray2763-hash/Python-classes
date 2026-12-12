num = int(input("Enter a number: "))

temp = num
reverse = 0

digit = temp % 10
print("Last digit:", digit)

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

print("Reverse of", num, "is", reverse)

count = 0
count += 1

print("Number of digits:", count)