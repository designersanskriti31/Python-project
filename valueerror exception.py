import math
print("\t------")
print("\tMenu")
print("\t------")
print("1.Square root")
print("2.Power")

ans='y'
while ans=='y':
    ch=int(input("Enter your choice:"))
    try:
        if ch==1:
            x=int(input("Enter num:"))
            a= math.sqrt(x)
            print(a)
        elif ch==2:
            x=int(input("Enter num:"))
            z=int(input("Enter the power:"))
            b=math.pow(x,z)
            print(b)
        else:
            print("Enter Valid choice")

    except ValueError:
            print("Enter correect Integer")
    ans=input("Want to enter more?(y/n):")
else:
        print("Thank you")

