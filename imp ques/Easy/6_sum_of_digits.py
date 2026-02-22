num = int (input("Enter the no: "))
count = 0
while num > 0:
    digit = num % 10
    count = count + digit
    num = num // 10


print("The sum of digits is ", count)
