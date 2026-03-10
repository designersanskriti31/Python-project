def isEmpty(st):
    if st==[]:
        return True
    else:
        return False
def Push(st,item):
    st.append(item)
    top=len(st)-1

def Pop(st):
    if isEmpty(st):
        return 'Underflow'
    else:
        item=st.pop()
        if len(st)==0:
            top=None
        else:
            top=len(st)-1
        return item

def Peek(st):
    if isEmpty(st):
        return "Underflow"
    else:
        top=len(st)-1
        return st[top]

def Display(st):
    if isEmpty()
    
