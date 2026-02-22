# Reverse a number

# Input: 1234
# Output: 4321
# Do it without converting to string.

num = int(input("Enter the no: "))

rev = 0
while num > 0:
        digit = num % 10
        rev = rev *10 + digit 
        num = num // 10


print(rev)     
