num = int(input("Enter the no: "))

real = copy = num
count = 0 


while num > 0:
    count += 1
    num = num // 10

power = 0
while real > 0:
    digit = real % 10
    power = power + digit ** count
    real = real // 10

if copy == power:
    print("Yes it's a Armstrong no!!")
else:
    print("No they are not...")



