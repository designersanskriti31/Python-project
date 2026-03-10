def Push(x):
    if len(st)>=max:
        print ("Stack Overflow")

    else:
        p=st.append(x)

def Pop():
    if len(st)<=0:
        print("Stack Overflow")

    else:
        r=st.pop()
        return r


st=[]
max=100
l=[1,15,20,18,18,19,20,21,22,25,30]
for i in l:
    if i%5==0:
        Push(i)
print("Stack top to bottom")
for i in st[ : : -1]:
    print(i)
