x=input("Enter your id:")
y=input("Enter your password:")
if x not in y and y=="123":
    print("Welcome to your classroom",x)
else:
    z=input("Reentre password:")
    if z==y:
        print("Welcome to your classroom",x)
    else:
        print("Try once again")       