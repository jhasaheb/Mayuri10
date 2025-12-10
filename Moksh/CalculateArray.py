def calculateArray(n):
    sum=0
    for i in range(len(n)):
        sum+=n[i]
    return sum


n=int(input("Enter the Number: "))
arr=[]
print("Enter the ",n,"Element in array: ")
for i in range(0,n):
    s=int(input(f"Enter the Value {i+1}: "))
    arr.append(s)
for i in range(0,len(arr)):
    print(f"The value of arr[{i}] is: {arr[i]}")

print("\nThe sum of array is: ",calculateArray(arr))
