a=float(input("Enter a number: "))
b=float(input("Enter b number: "))
o=input("Enter a operand (+,-,*,/) : ")
if(o=="+"):
    add=a+b
    print("Sum of numbers is: ",add)
elif(o=="-"):
    dif=a-b
    print("Difference of numbers is: ",dif)
elif(o=="*"):
    pro=a*b
    print("Product of numbers is: ",pro)
elif(o=="/"):
    if(b==0):
        print("The division is not possible!")
    else:
        div=a/b
        print("Division of numbers is: ",div)
else:
    print("The operand is invalid!,Enter the correct operand!!")
