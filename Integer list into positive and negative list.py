val=eval(input("Enter a list:"))
plist=[]
nlist=[]
s=len(val)
for i in range(s):
    if val[i]<0:
        nlist.append(val[i])
    elif val[i]>0:
        plist.append(val[i])
print("Main list:",val)
print("Positive list:",plist)
print("Negative number list:",nlist)
