#We Know:
#LCM * HCF = Num1 * num2 
#LCM = (num1 * num2) / HCF

#first take the inputs
a ,b = map(int, input("Enter the nos: ").split())
x, y = a, b
#find HCF

while b != 0:
    k = a % b
    a = b
    b = k


Hcf = a

Lcm = int((x*y) / Hcf)

print("The LCM of two nos is: ", Lcm)
