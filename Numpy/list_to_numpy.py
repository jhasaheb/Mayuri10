import numpy as np
n=int(input("Enter the Number: "))
arr=[]
print("Enter the ",n," Element in array")
for i in range(0,n):
    s=int(input(f"Enter the value {i+1}: "))
    arr.append(s)

print(arr)
print()
print(type(arr))

a=np.asarray(arr)
print(a)
print(type(a))
