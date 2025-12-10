a=int(input("enter a number: "))
b=int(input("enter a number: "))
operator=input("enter which operation to perform: ")
if(operator=="+"):
    print("addition = ",(a+b))
elif(operator=="-"):
    print("subtraction = ",(a-b))
elif(operator=="*"):
     print("multiplication = ",(a*b))
else:
    print("the input is invalid")
