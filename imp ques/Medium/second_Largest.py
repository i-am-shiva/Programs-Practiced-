def secondlargest(lst):
    first = second = float('-inf')
    for n in lst:
        
        if n > first:
            second = first
            first = n

        elif n > second and n!= first:
            second = n

    return second
        

inplst = list(map(int,input("Enter the no: ").split()))
x = secondlargest(inplst)
print(f"Second largest no in the list is: {x}")
         