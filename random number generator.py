import random
print("RANDOM NO FROM A DICE")
ans="y"
while ans=="y":
    x=random.randint(1,6)
    print(x)
    ans=input("Want more?(y/n):")
    if ans=="n":
        break

