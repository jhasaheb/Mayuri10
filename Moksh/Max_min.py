def minFunction(n):
    return min(n)
def maxFunction(n):
    return max(n)

n=int(input("Enter the Number: "))
arr=[]
print("Enter the ",n,"Element in array: ")
for i in range(0,n):
    s=int(input(f"Enter the Value {i+1}: "))
    arr.append(s)
for i in range(0,len(arr)):
    print(f"The value of arr[{i}] is: {arr[i]}")

print("\nThe maximum value of array is: ",maxFunction(arr))
print("\nThe minimum value of array is: ",minFunction(arr))


