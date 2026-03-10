aList=eval(input("Enter a list:"))
print("original list is:", aList)
n=len(aList)
for i in range(n):
    for j in range(0, n-1-i):
        if aList[j]>aList[j+1]:
            temp=aList[j]
            aList[j+1]=temp
print("List after bubble sorting:",aList)
