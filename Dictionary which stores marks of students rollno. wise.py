M={}
n=int(input("How many students?"))
for a in range(n):
    r,m=eval(input("Enter Roll No.,Marks:"))
    M[r]=m
print("Created dictionary")
print(M)
