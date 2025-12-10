a=int(input("enter a number: "))
rev=int(input("enter a number: "))
while(a!=0):
            temp=a%10
            rev=rev*10+temp
            a=a/10

print("the reverse: ",rev)

