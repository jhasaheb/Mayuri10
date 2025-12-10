def calulateArr(n):
    odd=even=0
    for i in range(len(n)):
        if(n[i]%2==0):
         even+=n[i]
        else:
           odd+=n[i]
    print("Toal even number is: ",even," and odd is: ",odd)

n=int(input("Enter the Number: "))
arr=[]
print("Enter the ",n,"Element in array: ")
for i in range(0,n):
    s=int(input(f"Enter the Value {i+1}: "))
    arr.append(s)
for i in range(0,len(arr)):
    print(f"The value of arr[{i}] is: {arr[i]}")

calulateArr(arr)
