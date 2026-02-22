# Strong Number

# Example: 145

# 1! + 4! + 5! = 145 → True

def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        x = n * fact(n-1)
    return x

num = int(input("Enter the no: "))
copy = num
count = 0
# while copy > 0:
#     digit = copy % 10
#     count = count + fact(digit)
#     copy = copy // 10

fac = [1] * 10
for i in range(1, 10):
    fac[i] = i * fac[i -1]

while copy > 0:
    digit = copy % 10
    count = count + fac[digit]
    copy = copy // 10


if num == count:
    print("yes it is a strong no !!!")
else:
    print("No it is not!!")


