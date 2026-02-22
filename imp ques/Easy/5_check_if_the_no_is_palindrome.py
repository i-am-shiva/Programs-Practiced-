num = int(input("Enter the no: "))
original = num
rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit 
    num = num // 10


print(rev)
if (original == rev):
    print("Its a palindrome!")
else:
    print("Its not a palindrome!")