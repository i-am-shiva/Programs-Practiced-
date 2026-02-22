num = int(input("Enter the no: "))
count = 0
if num == 1:
        print("digits : 1")
while num>0:
        count += 1
        num = num // 10

print("digits: ", count)