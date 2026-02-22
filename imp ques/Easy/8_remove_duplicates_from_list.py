# Remove duplicates from a list

# Input: [1,2,2,3,4,4,5]

# Output: [1,2,3,4,5]

# Without using set().

lst = list(map(int, input("Enter the numbers: ").split(",")))
real = []
for i in lst:
    if i not in real:
        real.append(i)
    
print(real)