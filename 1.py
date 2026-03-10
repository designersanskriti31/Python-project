alist=eval(input("Enter a list:"))
print("Original list:",alist)
n=len(alist)
for i in range(n):
    for j in range(0,n-1-i):
        if alist[j]>alist[j+1]:
            alist[j],alist[j+1]=alist[j+1],alist[j]
print("list after sorting:",alist)
