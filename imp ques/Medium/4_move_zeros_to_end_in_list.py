lst = [0,1,0,3,12]
non = []
for num in lst:
    if num != 0:
        non.append(num)


remain = len(lst) - len(non)
result = non + [0] * remain
print(result)