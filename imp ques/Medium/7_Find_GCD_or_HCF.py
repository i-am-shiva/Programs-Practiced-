# GCD stands for Greatest Common Divisor.

# It’s the largest number that divides two (or more) numbers exactly, without leaving a remainder.

# Example:

# Take 12 and 18

# Factors of 12 → 1, 2, 3, 4, 6, 12

# Factors of 18 → 1, 2, 3, 6, 9, 18

# Common factors → 1, 2, 3, 6
# 👉 The greatest one is 6

# So, GCD(12, 18) = 6

#there is one algorithm called euclidean algorithm
#1. Divide the large no by small no
#2. then divide small no by the divisor 
#3 then divide the small no of the second step by remainder of the second step 

# 48 ÷ 18 → remainder 12
# 18 ÷ 12 → remainder 6
# 12 ÷ 6 → remainder 0

# Boom 💥
# GCD = 6


a, b = map(int, input("Enter the no: ").split())
v = 1
while  v != 0:
    x = a % b
    a = b
    b = x
    if x == 0:
        v = 0
    
print("GCD: ", a)
