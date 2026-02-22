# Find the largest digit in a number

# Input: 47291

# Output: 9

num = abs(int(input("Enter the no: ")))
check = 0
while num > 0:
    digit = num % 10
    if digit > check:
        check = digit
    num = num // 10
print(check)