aList=eval(input("Enter a list:"))
print("original list is:", aList)
for i in range (1,len(aList)):
    key=aList[i]
    j=i-1
    while j>=0 and key<aList[j]:
        aList[j+1]=aList[j]
        j=j-1
    else:
        aList[j+1]=key
print("List after sorting:",aList)
